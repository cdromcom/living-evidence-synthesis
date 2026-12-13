import { useEffect, useState } from "react";
import type { NodeType } from "./data-shared";

// Client-side access to the compact node index (app/search-index.json/route.ts):
// id, type, title and tags for every node. Components that need to look up or
// search all nodes fetch it once, instead of importing the full graph
// (lib/data.ts), which would put the whole dataset in their JavaScript.
export type SearchIndexEntry = { id: string; type: NodeType; title: string; tags: string[] };

let indexPromise: Promise<SearchIndexEntry[]> | null = null;

export function loadSearchIndex(): Promise<SearchIndexEntry[]> {
  indexPromise ??= fetch("/search-index.json").then((r) => {
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    return r.json() as Promise<SearchIndexEntry[]>;
  });
  indexPromise.catch(() => {
    indexPromise = null; // let the next caller try again
  });
  return indexPromise;
}

/**
 * The node index, or an empty list until it has loaded (or if loading failed).
 * Nothing is fetched while `enabled` is false.
 */
export function useSearchIndex(enabled = true): SearchIndexEntry[] {
  const [entries, setEntries] = useState<SearchIndexEntry[]>([]);
  useEffect(() => {
    if (!enabled) return;
    let active = true;
    loadSearchIndex()
      .then((list) => {
        if (active) setEntries(list);
      })
      .catch((err) => console.error("Could not load /search-index.json", err));
    return () => {
      active = false;
    };
  }, [enabled]);
  return entries;
}
