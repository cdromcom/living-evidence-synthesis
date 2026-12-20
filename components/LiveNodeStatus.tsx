"use client";

import { useEffect, useState } from "react";
import { supabaseConfigured } from "@/lib/supabase";
import { loadReviews } from "@/lib/reviews";
import { useAuth } from "@/lib/useAuth";

/**
 * A node's live review status beside its vault status badge (design review fix 3, 2026-12-20).
 * The vault badge ("Initial AI draft") is frozen at the last export; this pill counts the
 * verdicts reviewers have saved for the node since, so the node page and /review agree.
 * Reviews are readable only when signed in, so signed-out visitors see nothing extra.
 */
export default function LiveNodeStatus({ nodeId }: { nodeId: string }) {
  const { session } = useAuth();
  const [counts, setCounts] = useState<{ verdicts: number; reviewers: number } | null>(null);

  useEffect(() => {
    if (!session || !supabaseConfigured) return;
    let live = true;
    loadReviews({ userId: session.user.id, nodeId }).then((r) => {
      if (!live || r.error) return;
      setCounts({ verdicts: r.reviews.length, reviewers: new Set(r.reviews.map((x) => x.reviewer_name)).size });
    });
    return () => {
      live = false;
    };
  }, [session, nodeId]);

  if (!counts || counts.verdicts === 0) return null;
  return (
    <span
      className="inline-block rounded-full border border-forest/30 bg-accent-wash px-2.5 py-0.5 text-xs font-semibold text-forest"
      title="Verdicts saved on this site since the vault was last exported"
    >
      Checked: {counts.verdicts} {counts.verdicts === 1 ? "verdict" : "verdicts"} from {counts.reviewers}{" "}
      {counts.reviewers === 1 ? "reviewer" : "reviewers"}
    </span>
  );
}
