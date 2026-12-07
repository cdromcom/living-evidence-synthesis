[Overview](../README.md) | [Architecture](architecture.md) | [Getting started](getting-started.md) | [Rendering and prompts](rendering-and-prompts.md) | **Review and build** | [Source pages](source-pages.md)

---

# Review backend and build reliability

## Review backend

Live, sign-in-gated accuracy review is backed by Supabase (Postgres + auth),
unlike the read-only reference site's frozen curation-status export. Auth
model: **open sign-in**. Any email can request a one-time code and start
reviewing; there's no invite-only roster (see `supabase/schema.sql` for the
alternative if you want to lock it down later).

The email carries both halves of a sign-in: an 8-digit code to type into
`/login`, and a link to click. Either works.

```mermaid
sequenceDiagram
    actor R as Reviewer
    participant App as Browser at /login
    participant SB as Supabase Auth
    participant SMTP as Brevo SMTP

    R->>App: enters email, "Send code"
    App->>SB: signInWithOtp({ email, emailRedirectTo })
    Note over SB: emailRedirectTo is honoured only if it matches uri_allow_list
    Note over SB: otherwise it is silently swapped for the single Site URL
    SB->>SMTP: render the Magic Link template
    SMTP->>R: 8-digit {{ .Token }} + {{ .ConfirmationURL }}
    alt types the code
        R->>App: enters the 8 digits
        App->>SB: verifyOtp({ email, token, type: "email" })
    else clicks the link
        R->>App: lands on emailRedirectTo with #access_token=...
        App->>SB: detectSessionInUrl consumes the URL fragment
    end
    SB-->>App: session
    App-->>R: signed in, sent on to /review
```

Setup (once):
1. Create a project at [supabase.com](https://supabase.com).
2. SQL Editor → run `supabase/schema.sql`.
3. Authentication → Providers → Email → enable, with signups allowed.
4. Project Settings → API → copy the Project URL + anon public key into
   `.env.local` (see `.env.example`).
5. **Configure custom SMTP — this is not optional.** Authentication → Emails →
   SMTP Settings, pointed at any transactional provider (this project uses
   Brevo's free tier: `smtp-relay.brevo.com`, port `587`, and note the
   Management API wants `smtp_port` as a *string*, not a number). Until you
   do, step 6 fails with:

   > Email template modification is not available for free tier projects using
   > the default email provider. Please upgrade your plan or configure a custom
   > SMTP provider.

   Supabase's built-in email sender is test-only and rate-limited to a couple
   of messages an hour, so this is needed for real reviewers regardless.
6. Authentication → Emails → **Magic Link** template → make sure it contains
   `{{ .Token }}`. The stock template only has `{{ .ConfirmationURL }}` (a
   link), but `/login` asks for a code, so with the stock template that form
   has nothing to type into it. Keeping both placeholders lets a reviewer use
   whichever half they prefer:

   ```html
   <h2>Sign in to the review site</h2>
   <p>Enter this code on the sign-in page:</p>
   <p style="font-size:28px;letter-spacing:6px"><strong>{{ .Token }}</strong></p>
   <p>Or <a href="{{ .ConfirmationURL }}">click here to sign in</a>.</p>
   ```

   The code's length is the project's `mailer_otp_length` (**8** here, not
   Supabase's stock 6). `app/login/page.tsx` hard-codes that length in its
   label, placeholder and `maxLength` — change both together or the form will
   describe a code that never arrives.
7. Authentication → URL Configuration:
   - **Redirect URLs** — add every origin the site runs on, as both the bare
     origin and a `/**` wildcard (`http://localhost:3000`,
     `http://localhost:3000/**`, and the same pair for production).
     `signInWithOtp` sends an explicit `emailRedirectTo` built from
     `NEXT_PUBLIC_SITE_URL` or the browser's origin, and Supabase honours it
     only if it matches this list. An empty list is not a no-op: it means
     *every* redirect silently falls back to Site URL.
   - **Site URL** — the public production address. On Vercel, take care to use
     the alias that is actually reachable without logging in
     (`living-evidence-synthesis.vercel.app`), not the team-suffixed or
     per-deployment hostnames, which sit behind Vercel's SSO wall and will show
     reviewers a Vercel login screen.

   To check both without sending an email, hand `/auth/v1/verify` a junk token
   and read where it redirects — an allow-listed `redirect_to` is echoed back,
   anything else reveals the current Site URL:

   ```bash
   curl -sD - -o /dev/null "$SUPABASE_URL/auth/v1/verify?token=junk&type=magiclink&redirect_to=https%3A%2F%2Fexample.com" | grep -i '^location:'
   ```

Each reviewer's verdict (✓ correct · ✎ edit · ✗ wrong · ⟳ missing · — n/a,
per `node-spec.md`'s vocabulary) is one row in `node_reviews`, submitted from
the widget on every node's detail page. `/review` shows the live aggregate
plus each submission, gated behind sign-in via Postgres row-level security
(`lib/supabase.ts`, `components/ReviewWidget.tsx`, `components/LiveReviewPanel.tsx`).

If `NEXT_PUBLIC_SUPABASE_URL`/`NEXT_PUBLIC_SUPABASE_ANON_KEY` are unset, the
review UI degrades gracefully (hidden/disabled) rather than erroring; the
rest of the site works fine without them.


## Build reliability

This project's first production build took an unreasonably long debugging
session to get green. The root causes, and what's now in place to stop them
recurring:

1. **Node version drift.** The system had Node 25 installed, newer than
   what Next.js 16.3.1's webpack build worker was tested against, which
   manifested as builds that looked hung (near-zero CPU for many minutes)
   rather than erroring cleanly. `.nvmrc` + `package.json#engines` now pin
   Node 22. `npm run dev`/`build` also run a preflight check that warns if
   you're on a newer major version.

2. **`outputFileTracingRoot` misconfiguration.** A stray lockfile one
   directory up made Next infer the workspace root as the whole home
   folder, so it tried to trace file output across an enormous unrelated
   tree. Fixed explicitly in `next.config.mjs`; don't remove it.

3. **Concurrent builds racing on `.next`.** Two build processes running at
   once (e.g. two terminals, or an agent + a human) both doing a clean
   build against the same directory caused real, hard-to-diagnose
   failures. `npm run dev`/`build` are now wrapped in `scripts/with-lock.sh`,
   an atomic `mkdir`-based lock; a second concurrent run fails fast with a
   clear message instead of racing silently. If a stale lock is left behind
   after a crash, remove it: `rm -rf .build.lock`.

4. **Resource contention from other apps.** A browser with hundreds of open
   tabs was starving the build of CPU/RAM. `scripts/preflight.mjs` (run
   automatically before `dev`/`build`) checks free memory and flags any
   process using >50% CPU before the build even starts.

5. **Don't trust `ps` CPU%/RSS alone to judge "hung" vs "slow."** `ps`'s
   coarse, decayed CPU% reading can look like ~0% even while a process is
   genuinely, busily compiling. This caused a real misdiagnosis (a
   throttling "fix" was applied that made a working build slower and look
   even more stuck). If a build looks frozen, use a real profiler before
   changing anything:
   ```bash
   sample <pid> 5      # macOS: 5-second stack sample, shows exactly what it's doing
   ```

6. **Build caching.** Repeated `rm -rf .next` before every retry (useful
   for a truly clean-room test, bad as a habit) means you always pay the
   worst-case cold-build cost. Let `.next/cache` persist between local
   builds unless you have a specific reason to nuke it.

7. **Test early, not just at the end.** The first real `next build` attempt
   happened only after the whole app (232 static pages, all routes) was
   already scaffolded, so every failure was slow and expensive to iterate
   on. For future feature work, run `npm run build` after small increments,
   not just once at the end.

8. **Escalate diagnostic method, not just the fix, after repeated failures.**
   If the same class of failure happens 2-3 times in a row, that's a signal
   to change *how* you're diagnosing it (e.g. jump to `sample`/a profiler)
   rather than trying another plausible-sounding config flag.

9. **iCloud Drive "Optimize Mac Storage" can evict `node_modules` files to
   zero-byte stubs.** `ls`/`stat` still report the correct logical size, so
   this looks like a genuine code or dependency bug (missing export,
   silent exit, `undefined` where a module should be). `du -k` on the
   specific file reports `0` when it's actually a stub; `brctl download
   <path>` re-materializes it. See `FIXES.md` §9 for the full story — it
   cost an entire session before being correctly diagnosed.
