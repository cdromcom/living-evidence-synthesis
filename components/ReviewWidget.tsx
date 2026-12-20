"use client";

import { KBD_CLASS } from "@/lib/ui";
import { useEffect, useId, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { supabase, supabaseConfigured, REVIEW_NOTE_MAX, type Verdict, type NodeReview } from "@/lib/supabase";
import { loadReviews } from "@/lib/reviews";
import { useAuth } from "@/lib/useAuth";
import { ACTIVE_VERDICTS, VERDICT_VOCAB } from "@/lib/ui";
import { CATEGORIES, OVERALL_DIMENSION, buildMultiIssueDraft, getCategory, verdictLabelFor, type Category } from "@/lib/review-categories";
import InfoTip, { Tip } from "./InfoTip";

const fieldClass =
  "w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest";

type Entry = { verdict: Verdict | ""; proposed: string; note: string };

function optionsFor(cat: Category): { key: Verdict; label: string; help?: string }[] {
  if (cat.kind === "judgment") return cat.dimension.verdicts.map((v) => ({ key: v.verdict, label: v.label, help: v.help }));
  if (cat.kind === "error") return [{ key: "wrong", label: "Error present", help: "You found this kind of error on this node." }];
  return ACTIVE_VERDICTS.map((v) => ({ key: v.key as Verdict, label: v.label, help: v.description }));
}

// A proposed correction belongs only to an Edit verdict; it is cleared on any
// other verdict and never saved or put in the GitHub issue draft otherwise.
const needsProposed = (v: Verdict | "") => v === "edit" || v === "edit-major" || v === "edit-minor";

const REPO = process.env.NEXT_PUBLIC_GITHUB_REPO || "cdromcom/living-evidence-synthesis";
const SITE = (process.env.NEXT_PUBLIC_SITE_URL || "").replace(/\/+$/, "");

export default function ReviewWidget({ nodeId, nodeTitle }: { nodeId: string; nodeTitle: string }) {
  const { session, loading: authLoading } = useAuth();
  const pathname = usePathname();
  const uid = useId();

  const [picked, setPicked] = useState<string[]>([OVERALL_DIMENSION]);
  const [entries, setEntries] = useState<Record<string, Entry>>({});
  const [reviews, setReviews] = useState<NodeReview[]>([]);
  const [loadingReviews, setLoadingReviews] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [viewMissing, setViewMissing] = useState(false);
  const [consent, setConsent] = useState(false);
  const [saving, setSaving] = useState(false);
  const [savedAt, setSavedAt] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);
  // Set by a submit click while something is missing; the messages then show next to those fields.
  const [triedSubmit, setTriedSubmit] = useState(false);
  // Delete: the review id waiting for confirmation, the one being deleted, and the outcome message.
  const [confirmDelete, setConfirmDelete] = useState<string | null>(null);
  const [deleting, setDeleting] = useState<string | null>(null);
  const [deleteMsg, setDeleteMsg] = useState<{ ok: boolean; text: string } | null>(null);

  const mineFor = (key: string) => (session ? reviews.find((r) => r.is_mine && r.dimension === key) : undefined);
  const hasAnyMine = session ? reviews.some((r) => r.is_mine) : false;
  // What the form shows for a category: what the reviewer has typed, else their saved review.
  const entryFor = (key: string): Entry =>
    entries[key] ?? {
      verdict: mineFor(key)?.verdict ?? "",
      proposed: mineFor(key)?.proposed ?? "",
      note: mineFor(key)?.note ?? "",
    };
  const patch = (key: string, p: Partial<Entry>) => {
    setSavedAt(null);
    setEntries((prev) => ({ ...prev, [key]: { ...entryFor(key), ...p } }));
  };
  const toggle = (key: string) => setPicked((prev) => (prev.includes(key) ? prev.filter((k) => k !== key) : [...prev, key]));

  async function refresh() {
    if (!session) return;
    setLoadingReviews(true);
    const r = await loadReviews({ userId: session.user.id, nodeId });
    setReviews(r.reviews);
    setViewMissing(r.viewMissing);
    setLoadError(r.error);
    setLoadingReviews(false);
  }

  useEffect(() => {
    if (!session) return;
    // A session or node change must show a loading state; this is not derivable during render.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [session, nodeId]);

  // Someone who has already reviewed has already agreed to the privacy notice.
  const [consentSeeded, setConsentSeeded] = useState(false);
  if (hasAnyMine && !consentSeeded) {
    setConsentSeeded(true);
    setConsent(true);
  }

  const ready = picked.length > 0 && picked.every((k) => entryFor(k).verdict);
  const missingVerdict = picked.filter((k) => !entryFor(k).verdict);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    // The button stays enabled (Dannaway p. 262): a click with something missing
    // shows a message next to it and moves focus to the first problem.
    if (!ready || !consent) {
      setTriedSubmit(true);
      const firstId =
        picked.length === 0
          ? `${uid}-cb-${CATEGORIES[0].key}`
          : missingVerdict.length > 0
            ? `${uid}-${missingVerdict[0]}-v0`
            : `${uid}-consent`;
      document.getElementById(firstId)?.focus();
      return;
    }
    if (!supabase || !session) return;
    setSaving(true);
    setError(null);
    const rows = picked.map((key) => {
      const en = entryFor(key);
      return {
        reviewer_id: session.user.id,
        node_id: nodeId,
        dimension: key,
        verdict: en.verdict,
        proposed: needsProposed(en.verdict) ? en.proposed || null : null,
        note: en.note || null,
      };
    });
    const { error } = await supabase.from("node_reviews").upsert(rows, { onConflict: "reviewer_id,node_id,dimension" });
    setSaving(false);
    if (error) {
      setError(error.message);
      return;
    }
    setSavedAt(Date.now());
    refresh();
  }

  async function deleteReview(r: NodeReview) {
    if (!supabase || !session) return;
    setDeleting(r.id);
    setDeleteMsg(null);
    // RLS (auth_delete_own in supabase/schema.sql) allows deleting only your own rows.
    const { error, count } = await supabase
      .from("node_reviews")
      .delete({ count: "exact" })
      .eq("reviewer_id", session.user.id)
      .eq("node_id", nodeId)
      .eq("dimension", r.dimension);
    setDeleting(null);
    setConfirmDelete(null);
    if (error || !count) {
      setDeleteMsg({ ok: false, text: `Could not delete your verdict: ${error ? error.message : "no saved verdict was found to delete."}` });
      return;
    }
    setEntries((prev) => {
      const next = { ...prev };
      delete next[r.dimension];
      return next;
    });
    setSavedAt(null);
    setDeleteMsg({ ok: true, text: "Your verdict was deleted. A GitHub issue you opened from it is not deleted." });
    refresh();
  }

  if (!supabaseConfigured) return null;

  const myAlias = reviews.find((r) => r.is_mine)?.reviewer_name;
  const issueDraft = buildMultiIssueDraft({
    nodeId,
    nodeTitle,
    nodeUrl: `${SITE || (typeof window === "undefined" ? "" : window.location.origin)}/nodes/${nodeId}`,
    entries: picked.map((key) => {
      const en = entryFor(key);
      return { categoryKey: key, verdictLabel: verdictLabelFor(key, en.verdict as Verdict) ?? VERDICT_VOCAB.find((v) => v.key === en.verdict)?.label ?? "", proposed: needsProposed(en.verdict) ? en.proposed : "", note: en.note };
    }),
  });
  const issueHref = `https://github.com/${REPO}/issues/new?` + new URLSearchParams({ title: issueDraft.title, body: issueDraft.body }).toString();
  const mainCats = CATEGORIES.filter((c) => c.kind !== "error");
  const errorCats = CATEGORIES.filter((c) => c.kind === "error");
  const anyErrorPicked = errorCats.some((c) => picked.includes(c.key));

  const checkbox = (c: Category) => (
    <label key={c.key} className="flex min-h-8 items-start gap-2 text-sm">
      <input
        id={`${uid}-cb-${c.key}`}
        type="checkbox"
        checked={picked.includes(c.key)}
        onChange={() => toggle(c.key)}
        className="mt-1 h-4 w-4"
      />
      <span>
        {c.label}
        {mineFor(c.key) && <span className="text-xs text-muted-ink"> (you reviewed this)</span>}
      </span>
    </label>
  );

  return (
    <section aria-labelledby={`${uid}-h`} className="rounded-lg border border-border bg-card">
      {/* Collapsed until clicked, to keep the sidebar quiet (JP, 2026-12-13). */}
      <details className="group">
      <summary
        aria-keyshortcuts="R"
        data-page-key="r"
        className="flex cursor-pointer list-none items-center justify-between gap-2 rounded-lg p-4 focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest [&::-webkit-details-marker]:hidden"
      >
        <h2 id={`${uid}-h`} className="type-panel flex items-center gap-2 font-semibold text-ink">
          Review this node
          <kbd aria-hidden className={KBD_CLASS}>R</kbd>
        </h2>
        <svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className="shrink-0 text-muted-ink transition-transform group-open:rotate-180">
          <path d="M6 9l6 6 6-6" />
        </svg>
      </summary>
      <div className="px-4 pb-4">
      {session && (
        <p className="text-xs text-muted-ink">
          Tick what applies. Submit saves your verdicts here; or open the same details as a GitHub issue.
        </p>
      )}

      {authLoading ? (
        <p role="status" className="text-sm text-muted-ink">
          Checking sign-in…
        </p>
      ) : !session ? (
        <p className="text-sm text-muted-ink">
          <Link href={`/login?next=${encodeURIComponent(pathname)}`} className="link-quiet font-semibold">
            Sign in
          </Link>{" "}
          to review this node or report a problem with it.
        </p>
      ) : (
        <form onSubmit={submit} className="mt-3 space-y-4">
          <fieldset>
            <legend className="text-xs font-semibold text-muted-ink">Categories (choose one or more)</legend>
            <div className="mt-1 space-y-0.5">{mainCats.map(checkbox)}</div>
            <details className="mt-1" open={anyErrorPicked || undefined}>
              <summary className="min-h-8 cursor-pointer text-sm text-muted-ink">Error types</summary>
              <div className="space-y-0.5">{errorCats.map(checkbox)}</div>
            </details>
          </fieldset>

          {picked.length === 0 && (
            <p role={triedSubmit ? "alert" : undefined} className={triedSubmit ? "text-xs font-medium text-destructive" : "text-xs text-muted-ink"}>
              Choose at least one category.
            </p>
          )}

          {picked.map((key) => {
            const cat = getCategory(key);
            if (!cat) return null;
            const en = entryFor(key);
            const opts = optionsFor(cat);
            const intro =
              cat.kind === "judgment"
                ? cat.dimension.help
                : cat.kind === "error"
                  ? "Mark this error type if you found it on this node."
                  : "One overall accuracy verdict for the node.";
            return (
              <fieldset key={key} className="space-y-2 rounded-md border border-border p-3">
                <legend className="px-1 text-xs font-semibold">{cat.label}</legend>
                <p className="text-xs text-muted-ink">{intro}</p>
                <div className="flex flex-wrap gap-1.5">
                  {opts.map((o, oi) => {
                    const v = VERDICT_VOCAB.find((x) => x.key === o.key)!;
                    const on = en.verdict === o.key;
                    const btn = (
                      <button
                        id={`${uid}-${key}-v${oi}`}
                        type="button"
                        aria-pressed={on}
                        onClick={() => patch(key, needsProposed(o.key) ? { verdict: o.key } : { verdict: o.key, proposed: "" })}
                        className="flex min-h-11 items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-medium transition-colors sm:min-h-8"
                        style={on ? { backgroundColor: v.color, borderColor: v.color, color: v.textColor } : { borderColor: "var(--color-border)" }}
                      >
                        <span className="mono" aria-hidden>
                          {v.symbol}
                        </span>
                        {o.label}
                      </button>
                    );
                    return o.help ? (
                      <Tip key={o.label} content={o.help} width="15rem">
                        {btn}
                      </Tip>
                    ) : (
                      <span key={o.label}>{btn}</span>
                    );
                  })}
                </div>
                {triedSubmit && !en.verdict && (
                  <p role="alert" className="text-xs font-medium text-destructive">Choose a verdict for {cat.label}.</p>
                )}

                {needsProposed(en.verdict) && (
                  <div>
                    <label htmlFor={`${uid}-${key}-prop`} className="block text-xs font-semibold text-muted-ink">
                      Proposed correction
                    </label>
                    <textarea
                      id={`${uid}-${key}-prop`}
                      value={en.proposed}
                      onChange={(e) => patch(key, { proposed: e.target.value })}
                      maxLength={REVIEW_NOTE_MAX}
                      rows={2}
                      className={`mt-1 ${fieldClass}`}
                    />
                  </div>
                )}

                <div>
                  <label htmlFor={`${uid}-${key}-note`} className="block text-xs font-semibold text-muted-ink">
                    Note (optional)
                  </label>
                  <textarea
                    id={`${uid}-${key}-note`}
                    value={en.note}
                    onChange={(e) => patch(key, { note: e.target.value })}
                    maxLength={REVIEW_NOTE_MAX}
                    rows={2}
                    className={`mt-1 ${fieldClass}`}
                  />
                </div>
              </fieldset>
            );
          })}

          <div className="flex items-center gap-2 text-xs text-muted-ink">
            <label className="flex items-center gap-2">
              <input
                id={`${uid}-consent`}
                type="checkbox"
                checked={consent}
                onChange={(e) => setConsent(e.target.checked)}
                aria-describedby={triedSubmit && !consent ? `${uid}-consent-error` : undefined}
                className="h-4 w-4"
              />
              <span>Agree to privacy notice</span>
            </label>
            <InfoTip label="About privacy" width="20rem">
              Privacy: your verdicts and notes are shown to other signed-in reviewers under a randomly assigned galaxy name
              {myAlias ? ` (yours is ${myAlias})` : ""}, which stays the same for all your reviews. Your email address is
              never shown to them. You can change or delete your reviews at any time.
            </InfoTip>
          </div>
          {triedSubmit && !consent && (
            <p id={`${uid}-consent-error`} role="alert" className="text-xs font-medium text-destructive">
              Tick the privacy agreement to submit.
            </p>
          )}

          <div className="flex items-center gap-3">
            <button
              type="submit"
              disabled={saving}
              className="min-h-11 rounded-lg bg-forest px-4 py-1.5 text-sm font-medium text-paper disabled:opacity-50 sm:min-h-9"
            >
              {saving
                ? "Saving…"
                : picked.length > 1
                  ? `Submit ${picked.length} verdicts`
                  : picked.length === 1 && mineFor(picked[0])
                    ? "Update verdict"
                    : "Submit verdict"}
            </button>
            {savedAt && !saving && (
              <span role="status" className="text-xs text-muted-ink">
                Saved.
              </span>
            )}
          </div>
          <p className="text-xs text-muted-ink">
            {ready ? (
              <a href={issueHref} target="_blank" rel="noopener noreferrer" className="underline hover:text-ink">
                Open these details as a GitHub issue
                <span className="sr-only"> (opens GitHub in a new tab)</span>
              </a>
            ) : (
              <span>Choose a verdict in each ticked category to open them as a GitHub issue.</span>
            )}
          </p>
          {error && (
            <p role="alert" className="text-xs text-destructive">
              Could not save: {error}
            </p>
          )}
        </form>
      )}

      {session && (
        <div className="mt-4 border-t border-border pt-3" aria-live="polite">
          <h3 className="type-label">
            {viewMissing ? "Your verdicts" : "All verdicts"}
            {!loadingReviews && !loadError ? ` (${reviews.length})` : ""}
          </h3>
          {deleteMsg && (
            <p role={deleteMsg.ok ? "status" : "alert"} className={`mt-1 text-xs ${deleteMsg.ok ? "text-muted-ink" : "text-destructive"}`}>
              {deleteMsg.text}
            </p>
          )}
          {viewMissing && (
            <p className="mt-1 text-xs text-muted-ink">Other reviewers’ verdicts will appear here once the site’s review list is switched on.</p>
          )}
          {loadingReviews ? (
            <p role="status" className="mt-2 text-xs text-muted-ink">
              Loading verdicts…
            </p>
          ) : loadError ? (
            <div role="alert" className="mt-2 text-xs text-destructive">
              Could not load verdicts: {loadError}{" "}
              <button type="button" onClick={() => refresh()} className="min-h-6 font-medium underline">
                Try again
              </button>
            </div>
          ) : reviews.length === 0 ? (
            <p className="mt-2 text-xs text-muted-ink">No verdicts yet for this node.</p>
          ) : (
            <ul className="mt-2 space-y-2">
              {reviews.map((r) => {
                const v = VERDICT_VOCAB.find((x) => x.key === r.verdict);
                const rc = getCategory(r.dimension);
                const catLabel = rc && rc.kind !== "overall" ? rc.label : null;
                const vLabel = verdictLabelFor(r.dimension, r.verdict) ?? v?.label;
                return (
                  <li key={r.id} className="flex items-start gap-2 text-xs">
                    <span
                      aria-hidden
                      className="mono flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-xs font-semibold"
                      style={{ backgroundColor: v?.color, color: v?.textColor }}
                    >
                      {v?.symbol}
                    </span>
                    <div>
                      <span className="font-medium">{r.reviewer_name}</span>
                      <span className="text-muted-ink">
                        {" "}
                        , {catLabel ? `${catLabel}: ` : ""}
                        {vLabel}
                      </span>
                      {r.note && <span className="text-muted-ink">: {r.note}</span>}
                      {r.is_mine &&
                        (confirmDelete === r.id ? (
                          <span className="ml-2 inline-flex flex-wrap items-center gap-2">
                            <span>Delete this verdict?</span>
                            <button
                              type="button"
                              onClick={() => deleteReview(r)}
                              disabled={deleting === r.id}
                              className="min-h-6 font-medium text-destructive underline disabled:opacity-50"
                            >
                              {deleting === r.id ? "Deleting…" : "Yes, delete"}
                            </button>
                            <button type="button" onClick={() => setConfirmDelete(null)} className="min-h-6 underline">
                              Cancel
                            </button>
                          </span>
                        ) : (
                          <button
                            type="button"
                            onClick={() => {
                              setDeleteMsg(null);
                              setConfirmDelete(r.id);
                            }}
                            className="ml-2 min-h-6 text-muted-ink underline hover:text-ink"
                          >
                            Delete<span className="sr-only"> your {catLabel ?? "overall"} verdict</span>
                          </button>
                        ))}
                    </div>
                  </li>
                );
              })}
            </ul>
          )}
        </div>
      )}
      </div>
      </details>
    </section>
  );
}
