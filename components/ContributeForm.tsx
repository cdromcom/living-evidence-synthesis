"use client";

import { useEffect, useMemo, useState } from "react";
import Fuse from "fuse.js";
import type { NodeType } from "@/lib/data-shared";
import { useSearchIndex } from "@/lib/searchIndex";
import { NODE_TYPE_LABELS } from "@/lib/ui";
import NodeTypeBadge from "./NodeTypeBadge";
import NodePicker from "./NodePicker";

const TYPE_OPTIONS: { value: NodeType; label: string; hint: string }[] = [
  { value: "QUE", label: "Question", hint: "an unknown the work addresses" },
  { value: "CLM", label: "Claim", hint: "a generalization across evidence" },
  { value: "EVD", label: "Evidence", hint: "one observation from one source" },
  { value: "CVT", label: "Caveat", hint: "a limitation qualifying evidence" },
  { value: "SRC", label: "Source", hint: "a paper this corpus cites" },
];

/** The type picker's columns: questions and the claims that answer them, evidence and its caveats, then sources. */
const TYPE_GROUPS: { title: string; types: NodeType[] }[] = [
  { title: "Questions and claims", types: ["QUE", "CLM"] },
  { title: "Evidence and caveats", types: ["EVD", "CVT"] },
  { title: "Sources", types: ["SRC"] },
];

const MIN_WORDS = 50;
const MAX_WORDS = 250;

function countWords(s: string) {
  return s.trim() ? s.trim().split(/\s+/).length : 0;
}

export default function ContributeForm() {
  const [auth, setAuth] = useState<{ signedIn: boolean; login?: string } | null>(null);
  const [type, setType] = useState<NodeType>("CLM");
  const [title, setTitle] = useState("");
  const [citekey, setCitekey] = useState("");
  const [body, setBody] = useState("");
  const [quote, setQuote] = useState("");
  const [citation, setCitation] = useState("");
  const [page, setPage] = useState("");
  const [figureRef, setFigureRef] = useState("");
  const [screenshot, setScreenshot] = useState("");
  const [addresses, setAddresses] = useState<string[]>([]);
  const [supports, setSupports] = useState<string[]>([]);
  const [derivedFrom, setDerivedFrom] = useState<string[]>([]);
  const [qualifies, setQualifies] = useState<string[]>([]);
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState<{ compareUrl: string } | null>(null);
  const [error, setError] = useState<string | null>(null);
  // Field messages appear only after a submit attempt, then update as fields are fixed.
  const [triedSubmit, setTriedSubmit] = useState(false);

  useEffect(() => {
    fetch("/api/github/me")
      .then((r) => r.json())
      .then(setAuth)
      .catch(() => setAuth({ signedIn: false }));
  }, []);

  const nodes = useSearchIndex(auth?.signedIn === true);
  const dupFuse = useMemo(() => new Fuse(nodes, { keys: ["title"], threshold: 0.3 }), [nodes]);
  const duplicates = useMemo(() => {
    if (title.trim().length < 6) return [];
    return dupFuse.search(title).slice(0, 3);
  }, [dupFuse, title]);

  const words = countWords(body);
  const wordsOk = words >= MIN_WORDS && words <= MAX_WORDS;

  function resetEdges() {
    setAddresses([]);
    setSupports([]);
    setDerivedFrom([]);
    setQualifies([]);
  }

  const pageOk = /^[A-Za-z]{0,3}\d{1,5}([\u2013-]\d{1,5})?$/.test(page.trim());

  // What still needs filling in, in the order the fields appear. The submit
  // button stays enabled (Dannaway p. 262); a click with anything here shows
  // the messages next to those fields and moves focus to the first one.
  const needsQuote = type === "EVD" || type === "CVT";
  const problems: Record<string, string> = {};
  if (!title.trim()) problems.title = "Enter a title.";
  if (type === "SRC" && !citekey.trim()) problems.citekey = "Enter the citekey.";
  if (!wordsOk) problems.body = `Write ${MIN_WORDS} to ${MAX_WORDS} words (now ${words}).`;
  if (needsQuote && !quote.trim()) problems.quote = "Paste the verbatim quote from the paper.";
  if (needsQuote && !pageOk) problems.page = "Enter the printed page number, such as 5 or 12-14.";
  if (type === "CLM" && addresses.length === 0) problems["pick-addresses"] = "Choose at least one question this claim addresses.";
  if (type === "EVD" && derivedFrom.length === 0) problems["pick-derived-from"] = "Choose the source this evidence comes from.";
  if (type === "CVT" && qualifies.length === 0) problems["pick-qualifies"] = "Choose at least one evidence node this caveat applies to.";
  const FIELD_ORDER = ["title", "citekey", "body", "quote", "page", "pick-addresses", "pick-derived-from", "pick-qualifies"];
  const firstProblem = FIELD_ORDER.find((id) => problems[id]);
  const fieldError = (id: string) => (triedSubmit ? problems[id] : undefined);
  const errorProps = (id: string) =>
    fieldError(id) ? { "aria-invalid": true as const, "aria-describedby": `${id}-error` } : {};

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (firstProblem) {
      setTriedSubmit(true);
      document.getElementById(firstProblem)?.focus();
      return;
    }
    setError(null);
    setSubmitting(true);
    try {
      const res = await fetch("/api/contribute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          type,
          title,
          body,
          citekey: type === "SRC" ? citekey : undefined,
          ...(type === "EVD" || type === "CVT" ? { quote, citation, page, figureRef, screenshot } : {}),
          edges: { addresses, supports, derivedFrom, qualifies },
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Submission failed");
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Submission failed");
    } finally {
      setSubmitting(false);
    }
  }

  if (auth === null) return null;

  if (!auth.signedIn) {
    return (
      <div className="rounded-lg border border-border bg-card p-5">
        <h2 className="type-h3 font-semibold">Sign in to contribute</h2>
        <p className="mt-1.5 max-w-[36em] text-sm text-muted-ink">
          Signing in with GitHub lets you submit a draft node directly. We
          fork this repo into your account, commit your draft on a branch,
          and hand you a link to open the pull request yourself. Nothing is
          published without your final click on GitHub.
        </p>
        <a
          href="/api/github/login?next=/contribute"
          className="mt-4 inline-flex items-center gap-2 rounded-lg bg-forest px-4 py-2 text-sm font-medium text-paper"
        >
          Sign in with GitHub
        </a>
      </div>
    );
  }

  if (result) {
    return (
      <div className="rounded-lg border border-border bg-card p-5">
        <h2 className="type-h3 font-semibold">Draft committed</h2>
        <p className="mt-1.5 max-w-[36em] text-sm text-muted-ink">
          Your draft is on a branch in your fork. Open the pull request to
          finish: review the diff, add a description if you like, and click
          “Create pull request” on GitHub.
        </p>
        <a
          href={result.compareUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="mt-4 inline-flex items-center gap-2 rounded-lg bg-forest px-4 py-2 text-sm font-medium text-paper"
        >
          Open pull request on GitHub<span className="sr-only"> (opens in a new tab)</span> ↗
        </a>
        <button
          type="button"
          onClick={() => {
            setResult(null);
            setTitle("");
            setBody("");
            setQuote("");
            setCitation("");
            setPage("");
            setFigureRef("");
            setScreenshot("");
            resetEdges();
          }}
          className="ml-3 min-h-8 text-sm text-muted-ink underline hover:text-ink"
        >
          Submit another
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={submit} noValidate className="rounded-lg border border-border bg-card p-5">
      <div className="flex items-center justify-between">
        <h2 className="type-h3 font-semibold">Draft a node</h2>
        <span className="text-xs text-muted-ink">
          Signed in as <span className="font-medium text-ink">{auth.login}</span>
        </span>
      </div>

      <fieldset className="mt-4">
        <legend className="block text-xs font-semibold text-muted-ink">
          Type
        </legend>
        {/* Three columns on desktop, one on phones, each stacking related types (JP, 2026-12-13). */}
        <div className="mt-1.5 grid grid-cols-1 gap-4 lg:grid-cols-3">
          {TYPE_GROUPS.map((group) => (
            <div key={group.title}>
              <p className="text-xs text-muted-ink">{group.title}</p>
              <div className="mt-1 space-y-1.5">
                {group.types.map((value) => {
                  const opt = TYPE_OPTIONS.find((o) => o.value === value)!;
                  return (
                    <button
                      key={opt.value}
                      type="button"
                      aria-pressed={type === opt.value}
                      onClick={() => {
                        setType(opt.value);
                        resetEdges();
                      }}
                      // The chosen type is ringed in the accent colour; the others stay at full strength (no faded text).
                      className={`flex w-full min-h-11 flex-col items-start gap-1 rounded-md border-2 bg-paper px-2 py-1.5 text-left ${
                        type === opt.value ? "border-forest" : "border-border hover:border-forest/40"
                      }`}
                    >
                      <NodeTypeBadge type={opt.value} />
                      <span className="text-xs text-muted-ink">{opt.hint}</span>
                    </button>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      </fieldset>

      <div className="mt-4">
        <label className="block text-xs font-semibold text-muted-ink" htmlFor="title">
          Title
        </label>
        <input
          id="title"
          required
          {...errorProps("title")}
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder={
            type === "SRC" ? "Full citation or paper title" : "A short, specific, readable title"
          }
          className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
        />
        {fieldError("title") && (
          <p id="title-error" className="mt-1 text-xs font-medium text-destructive">{fieldError("title")}</p>
        )}
        {duplicates.length > 0 && (
          <div role="status" className="mt-1.5 rounded-md border border-verdict-edit/40 bg-accent-wash p-2 text-xs">
            <p className="font-medium">Possibly already covered:</p>
            <ul className="mt-1 space-y-0.5">
              {duplicates.map((d) => (
                <li key={d.item.id} className="flex items-center gap-1.5">
                  <NodeTypeBadge type={d.item.type} />
                  <span className="mono text-muted-ink" title={`${NODE_TYPE_LABELS[d.item.type]} node ${d.item.id}`}>{d.item.id}</span>
                  <span className="truncate">{d.item.title}</span>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {type === "SRC" && (
        <div className="mt-4">
          <label className="block text-xs font-semibold text-muted-ink" htmlFor="citekey">
            Citekey
          </label>
          <input
            id="citekey"
            required
            {...errorProps("citekey")}
            value={citekey}
            onChange={(e) => setCitekey(e.target.value)}
            placeholder="e.g. smithExampleFinding2026"
            className="mono mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
          />
          {fieldError("citekey") && (
          <p id="citekey-error" className="mt-1 text-xs font-medium text-destructive">{fieldError("citekey")}</p>
        )}
        </div>
      )}

      <div className="mt-4">
        <label className="flex items-center justify-between text-xs font-semibold text-muted-ink" htmlFor="body">
          <span>Body (50-250 words)</span>
          <span id="body-count" className={wordsOk ? "text-forest" : "text-muted-ink"}>{words} words</span>
        </label>
        <textarea
          id="body"
          required
          aria-invalid={fieldError("body") ? true : undefined}
          aria-describedby={fieldError("body") ? "body-count body-error" : "body-count"}
          rows={6}
          value={body}
          onChange={(e) => setBody(e.target.value)}
          placeholder="Self-contained prose. For Evidence: the finding plus a verbatim quote and page locator. For Claims: the generalization, present tense."
          className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
        />
        {fieldError("body") && (
          <p id="body-error" className="mt-1 text-xs font-medium text-destructive">{fieldError("body")}</p>
        )}
      </div>

      {(type === "EVD" || type === "CVT") && (
        <div className="mt-4 space-y-4">
          <div>
            <label className="block text-xs font-semibold text-muted-ink" htmlFor="quote">
              Verbatim quote (required)
            </label>
            <textarea
              id="quote"
              rows={3}
              {...errorProps("quote")}
              maxLength={1500}
              value={quote}
              onChange={(e) => setQuote(e.target.value)}
              placeholder="Copy the exact sentence(s) from the paper that ground this node."
              className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
            />
            {fieldError("quote") && (
          <p id="quote-error" className="mt-1 text-xs font-medium text-destructive">{fieldError("quote")}</p>
        )}
          </div>
          <div className="grid gap-4 sm:grid-cols-2">
            <div>
              <label className="block text-xs font-semibold text-muted-ink" htmlFor="citation">
                Citation
              </label>
              <input
                id="citation"
                value={citation}
                onChange={(e) => setCitation(e.target.value)}
                placeholder="e.g. Sarol et al., 2024"
                className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-muted-ink" htmlFor="page">
                Printed journal page (required)
              </label>
              <input
                id="page"
                aria-invalid={fieldError("page") ? true : undefined}
                aria-describedby={fieldError("page") ? "page-error page-help" : "page-help"}
                value={page}
                onChange={(e) => setPage(e.target.value)}
                placeholder="e.g. 5"
                className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
              />
              {fieldError("page") && (
          <p id="page-error" className="mt-1 text-xs font-medium text-destructive">{fieldError("page")}</p>
        )}
              <p id="page-help" className="mt-1 text-xs text-muted-ink">
                The number printed on the page, not the PDF page position.
              </p>
            </div>
            <div>
              <label className="block text-xs font-semibold text-muted-ink" htmlFor="figureRef">
                Table or figure reference
              </label>
              <input
                id="figureRef"
                value={figureRef}
                onChange={(e) => setFigureRef(e.target.value)}
                placeholder="e.g. Table 1"
                className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-muted-ink" htmlFor="screenshot">
                Screenshot filename
              </label>
              <input
                id="screenshot"
                aria-describedby="screenshot-help"
                value={screenshot}
                onChange={(e) => setScreenshot(e.target.value)}
                placeholder="e.g. smithExample2026-evd-p5-1.png"
                className="mt-1.5 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
              />
              <p id="screenshot-help" className="mt-1 text-xs text-muted-ink">
                Add the image file to the pull request under vault/**/Attachments/.
              </p>
            </div>
          </div>
        </div>
      )}

      <div className="mt-4 space-y-4">
        {type === "CLM" && (
          <>
            <NodePicker
              nodes={nodes}
              label="Addresses (required)"
              hint="Which existing Question(s) does this claim respond to?"
              targetType="QUE"
              value={addresses}
              onChange={setAddresses}
              inputId="pick-addresses"
              error={fieldError("pick-addresses")}
            />
            <NodePicker
              nodes={nodes}
              label="Supporting evidence (optional)"
              hint="Existing Evidence nodes that already support this claim."
              targetType="EVD"
              value={supports}
              onChange={setSupports}
            />
          </>
        )}
        {type === "EVD" && (
          <>
            <NodePicker
              nodes={nodes}
              label="Derived from (required)"
              hint="Which Source is this observation drawn from?"
              targetType="SRC"
              value={derivedFrom}
              onChange={setDerivedFrom}
              inputId="pick-derived-from"
              error={fieldError("pick-derived-from")}
            />
            <NodePicker
              nodes={nodes}
              label="Supports claim(s) (optional)"
              hint="Existing Claims this evidence bears on."
              targetType="CLM"
              value={supports}
              onChange={setSupports}
            />
          </>
        )}
        {type === "CVT" && (
          <NodePicker
            nodes={nodes}
            label="Applies to (required)"
            hint="Which Evidence node(s) does this caveat qualify?"
            targetType="EVD"
            value={qualifies}
            onChange={setQualifies}
            inputId="pick-qualifies"
            error={fieldError("pick-qualifies")}
          />
        )}
      </div>

      <div className="mt-5">
        <div className="flex items-center gap-3">
          <button
            type="submit"
            disabled={submitting}
            className="rounded-lg bg-forest px-4 py-2 text-sm font-medium text-paper disabled:opacity-50"
          >
            {submitting ? "Committing draft…" : "Submit as draft PR"}
          </button>
          {triedSubmit && firstProblem && (
            <p role="alert" className="text-xs font-medium text-destructive">
              {Object.keys(problems).length === 1
                ? "One field needs attention; see the message under it."
                : `${Object.keys(problems).length} fields need attention; see the messages under them.`}
            </p>
          )}
        </div>
      </div>
      {error && <p role="alert" className="mt-2 text-xs text-destructive">{error}</p>}
    </form>
  );
}
