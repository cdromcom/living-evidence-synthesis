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

  // The seven verdicts, each with its meaning; clicking one filters the table (JP, 2026-12-14).
  const verdictButtons = (
    <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3" role="group" aria-label="Filter reviews by verdict">
      {VERDICT_VOCAB.map((v) => {
        const on = filter === v.key;
        return (
          <button
            key={v.key}
            type="button"
            aria-pressed={on}
            disabled={!showCounts}
            onClick={() => setFilter(on ? null : v.key)}
            className={`flex items-start gap-3 rounded-lg border px-3 py-2.5 text-left transition-colors disabled:cursor-default ${
              on ? "border-forest bg-forest/10" : "border-border hover:border-forest/60"
            }`}
          >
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
          </button>
        );
      })}
    </div>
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
          <Link href="/login?next=/review" className="text-forest">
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

  return (
    <div className="mt-4 space-y-6">
      {viewMissing && (
        <p className="text-sm text-muted-ink">Showing only your own reviews. Everyone’s reviews will appear here once the site’s review list is switched on.</p>
      )}
      {verdictButtons}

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
