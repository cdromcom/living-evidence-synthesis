"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { supabaseConfigured, type NodeReview } from "@/lib/supabase";
import { loadReviews } from "@/lib/reviews";
import { useAuth } from "@/lib/useAuth";
import { VERDICT_VOCAB } from "@/lib/ui";
import { getCategory, verdictLabelFor } from "@/lib/review-categories";
import { useSearchIndex } from "@/lib/searchIndex";
import NodeTypeBadge from "./NodeTypeBadge";
import { NODE_TYPE_ORDER } from "@/lib/data-shared";
import { NODE_TYPE_PLURAL } from "@/lib/ui";

export default function LiveReviewPanel() {
  const { session, loading: authLoading } = useAuth();
  const [reviews, setReviews] = useState<NodeReview[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [viewMissing, setViewMissing] = useState(false);
  const [filter, setFilter] = useState<string | null>(null);

  useEffect(() => {
    // `loading` is only ever read once the JSX below already knows `session`
    // is truthy (the `!session` branch renders and returns first), so
    // there's nothing to reset here when there's no session to fetch for.
    if (!session) return;
    loadReviews({ userId: session.user.id, limit: 200 }).then((r) => {
      setReviews(r.reviews);
      setViewMissing(r.viewMissing);
      setError(r.error);
      setLoading(false);
    });
  }, [session]);

  // Node type for each review's badge, from the compact index rather than the full graph.
  const nodeIndex = useSearchIndex(reviews.length > 0);
  const nodeById = useMemo(() => new Map(nodeIndex.map((n) => [n.id, n])), [nodeIndex]);

  const counts: Record<string, number> = {};
  for (const r of reviews) counts[r.verdict] = (counts[r.verdict] ?? 0) + 1;
  const showCounts = Boolean(session) && !loading && !error;

  // The verdicts, each with its meaning, in order of severity. Signed in, clicking one filters the
  // table (JP, 2026-12-14); signed out they are a plain legend, not disabled buttons (design review, 2026-12-20).
  const shownVocab = VERDICT_VOCAB.filter((v) => !("legacy" in v && v.legacy) || (counts[v.key] ?? 0) > 0);
  const verdictCard = (v: (typeof VERDICT_VOCAB)[number]) => (
    <>
      <span
        aria-hidden
        className="mono mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-xs font-semibold"
        style={{ backgroundColor: v.color, color: v.textColor }}
      >
        {v.symbol}
      </span>
      <span className="min-w-0">
        <span className="block text-sm font-semibold">
          {v.label}
          {showCounts && <span className="mono ml-2 font-normal text-muted-ink">{counts[v.key] ?? 0}</span>}
        </span>
        <span className="block text-xs text-muted-ink">{v.description}</span>
      </span>
    </>
  );
  const verdictButtons = showCounts ? (
    <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3" role="group" aria-label="Filter reviews by verdict">
      {shownVocab.map((v) => {
        const on = filter === v.key;
        return (
          <button
            key={v.key}
            type="button"
            aria-pressed={on}
            onClick={() => setFilter(on ? null : v.key)}
            className={`flex items-start gap-3 rounded-lg border px-3 py-2.5 text-left transition-colors ${
              on ? "border-forest bg-forest/10" : "border-border hover:border-forest/60"
            }`}
          >
            {verdictCard(v)}
          </button>
        );
      })}
    </div>
  ) : (
    <ul className="grid gap-x-4 gap-y-2 sm:grid-cols-2 lg:grid-cols-3" aria-label="Verdict scale">
      {shownVocab.map((v) => (
        <li key={v.key} className="flex items-start gap-3 px-1 py-1">
          {verdictCard(v)}
        </li>
      ))}
    </ul>
  );

  if (!supabaseConfigured) {
    return (
      <div className="mt-4 space-y-4">
        {verdictButtons}
        <p className="text-sm text-muted-ink">Live review backend not configured on this deployment.</p>
      </div>
    );
  }

  if (authLoading) return <p role="status" className="mt-2 text-sm text-muted-ink">Checking sign-in…</p>;

  if (!session) {
    return (
      <div className="mt-4 space-y-4">
        {verdictButtons}
        <p className="text-sm text-muted-ink">
          <Link href="/login?next=/review" className="link-quiet">
            Sign in
          </Link>{" "}
          to see the reviews and filter them by verdict.
        </p>
      </div>
    );
  }

  if (loading) return <p role="status" className="mt-2 text-sm text-muted-ink">Loading reviews…</p>;
  if (error) return <p role="alert" className="mt-2 text-sm text-destructive">Could not load reviews: {error}</p>;

  const shown = filter ? reviews.filter((r) => r.verdict === filter) : reviews;

  // Live coverage (design review fix 3, 2026-12-20): how many current nodes of each type have at
  // least one verdict, and how many verdicts sit on retired IDs (an earlier extraction or a pre-2023
  // source). Those verdicts judged text that is no longer in the graph, so they are not moved onto
  // the new nodes; their links open the retired node's page instead of a 404.
  const indexReady = nodeIndex.length > 0;
  const checkedIds = new Set(reviews.filter((r) => nodeById.has(r.node_id)).map((r) => r.node_id));
  const retiredVerdicts = indexReady ? reviews.filter((r) => !nodeById.has(r.node_id)).length : 0;
  const coverage = NODE_TYPE_ORDER.map((t) => {
    const total = nodeIndex.filter((n) => n.type === t).length;
    const checked = nodeIndex.filter((n) => n.type === t && checkedIds.has(n.id)).length;
    return { t, total, checked };
  });

  return (
    <div className="mt-4 space-y-6">
      {viewMissing && (
        <p className="text-sm text-muted-ink">Showing only your own reviews. Everyone’s reviews will appear here once the site’s review list is switched on.</p>
      )}
      {verdictButtons}

      {indexReady && reviews.length > 0 && (
        <div className="rounded-lg border border-border p-4">
          <h3 className="text-sm font-semibold">Human-checked so far</h3>
          <ul className="mt-2 grid gap-x-6 gap-y-1 text-sm sm:grid-cols-3 lg:grid-cols-5">
            {coverage.map(({ t, total, checked }) => (
              <li key={t}>
                <span className="text-muted-ink">{NODE_TYPE_PLURAL[t]}</span>{" "}
                <span className="mono">
                  {checked} of {total}
                </span>
              </li>
            ))}
          </ul>
          {retiredVerdicts > 0 && (
            <p className="mt-3 text-sm text-muted-ink">
              {retiredVerdicts} of the {reviews.length} verdicts are on retired node IDs. They judged nodes from an earlier
              extraction (or from a source published before 2023) that are no longer in the graph, so they are kept for the
              record and not counted above. Their links open the retired node’s page.
            </p>
          )}
        </div>
      )}

      {shown.length === 0 ? (
        <p className="text-sm text-muted-ink">
          {reviews.length === 0 ? "No reviews submitted yet. Open any node page to be the first." : "No reviews with this verdict yet."}
        </p>
      ) : (
        <div className="overflow-x-auto rounded-lg border border-border" tabIndex={0} role="region" aria-label="Live review submissions table">
          <table className="w-full min-w-[600px] border-collapse text-sm">
            <caption className="sr-only">Live review submissions, newest first</caption>
            <thead>
              <tr className="bg-muted-surface">
                <th scope="col" className="p-3 text-left text-xs font-semibold text-muted-ink">
                  Node
                </th>
                <th scope="col" className="p-3 text-left text-xs font-semibold text-muted-ink">
                  Category and verdict
                </th>
                <th scope="col" className="p-3 text-left text-xs font-semibold text-muted-ink">
                  Reviewer
                </th>
                <th scope="col" className="p-3 text-left text-xs font-semibold text-muted-ink">
                  Note
                </th>
              </tr>
            </thead>
            <tbody>
              {shown.map((r) => {
                const v = VERDICT_VOCAB.find((x) => x.key === r.verdict);
                const node = nodeById.get(r.node_id);
                return (
                  <tr key={r.id} className="border-t border-border">
                    <th scope="row" className="p-3 text-left font-normal">
                      <Link
                        href={`/nodes/${r.node_id}`}
                        className="flex items-center gap-2 hover:text-forest"
                      >
                        {node && (
                          <NodeTypeBadge type={node.type} />
                        )}
                        <span className="mono text-xs">{r.node_id}</span>
                        {indexReady && !node && (
                          <span className="rounded-full border border-border px-2 py-0.5 text-xs text-muted-ink">retired</span>
                        )}
                      </Link>
                    </th>
                    <td className="p-3">
                      <span className="inline-flex items-center gap-2">
                        <span
                          aria-hidden
                          className="mono inline-flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-xs font-semibold"
                          style={{ backgroundColor: v?.color, color: v?.textColor }}
                        >
                          {v?.symbol}
                        </span>
                        <span className="text-xs">
                          {(() => {
                            const rc = getCategory(r.dimension);
                            return rc && rc.kind !== "overall" ? `${rc.label}: ` : "";
                          })()}
                          {verdictLabelFor(r.dimension, r.verdict) ?? v?.label}
                        </span>
                      </span>
                    </td>
                    <td className="p-3 text-xs text-muted-ink">{r.reviewer_name}</td>
                    <td className="p-3 text-xs text-muted-ink">{r.note || "—"}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
