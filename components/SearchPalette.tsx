"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { useRouter, usePathname } from "next/navigation";
import type Fuse from "fuse.js";
import { Search, X } from "lucide-react";
import { GRAPH_SELECT_NODE_EVENT } from "@/lib/ui";
import { loadSearchIndex, type SearchIndexEntry as Entry } from "@/lib/searchIndex";
import type { NodeType } from "@/lib/data-shared";
import NodeTypeBadge from "./NodeTypeBadge";
import { useModKey } from "./Kbd";

const MAX_RESULTS = 8;
// Singular and plural, in the site's usual type order (question to source).
const TYPE_NOUNS: Record<NodeType, [string, string]> = {
  QUE: ["question", "questions"],
  CLM: ["claim", "claims"],
  EVD: ["evidence", "evidence"],
  CVT: ["caveat", "caveats"],
  SRC: ["source", "sources"],
};

/** Count per node type, in the site's type order, for the type chips. */
function countByType(types: NodeType[]): [NodeType, number][] {
  const counts = new Map<NodeType, number>();
  for (const t of types) counts.set(t, (counts.get(t) ?? 0) + 1);
  return (Object.keys(TYPE_NOUNS) as NodeType[]).filter((t) => counts.get(t)).map((t) => [t, counts.get(t)!]);
}

/** e.g. "50 questions" "184 claims", each chip with its node type's icon. */
function TypeCountChips({ counts }: { counts: [NodeType, number][] }) {
  return (
    <span className="inline-flex flex-wrap gap-1.5 align-middle">
      {counts.map(([t, n]) => (
        <NodeTypeBadge key={t} type={t} plural count={n} />
      ))}
    </span>
  );
}

// The index (app/search-index.json/route.ts) and Fuse are loaded the first
// time search opens, not with every page: importing the full graph here put
// it in the JavaScript of every route.
let fusePromise: Promise<Fuse<Entry>> | null = null;
function loadFuse(): Promise<Fuse<Entry>> {
  fusePromise ??= Promise.all([
    import("fuse.js"),
    loadSearchIndex(),
  ]).then(([{ default: FuseCtor }, entries]) => new FuseCtor(entries, { keys: ["title", "tags", "id"], threshold: 0.35 }));
  fusePromise.catch(() => {
    fusePromise = null; // let the next open try again
  });
  return fusePromise;
}

export default function SearchPalette() {
  const router = useRouter();
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const mod = useModKey();
  const inputRef = useRef<HTMLInputElement>(null);
  const panelRef = useRef<HTMLDivElement>(null);
  // The element that had focus before the dialog opened; focus returns there on close.
  const returnFocusRef = useRef<HTMLElement | null>(null);
  const [fuse, setFuse] = useState<Fuse<Entry> | null>(null);
  // Node counts for the empty search, from the same lazily loaded index.
  const [summary, setSummary] = useState<{ total: number; counts: [NodeType, number][] } | null>(null);
  const [loadError, setLoadError] = useState(false);
  // Result highlighted by the arrow keys; Enter opens it.
  const [active, setActive] = useState(0);
  const listRef = useRef<HTMLUListElement>(null);
  const pointerRef = useRef<{ x: number; y: number } | null>(null);

  const allResults = useMemo(() => {
    if (!fuse || !query.trim()) return [];
    return fuse.search(query);
  }, [fuse, query]);
  const results = allResults.slice(0, MAX_RESULTS);

  useEffect(() => {
    function onKeyDown(e: KeyboardEvent) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        // One dialog at a time: not over the keyboard shortcuts panel.
        if (document.querySelector('[aria-labelledby="shortcuts-title"]')) return;
        // Functional update (not the closed-over `open`) since this listener
        // is registered once at mount and never re-registered — resetting
        // the query lives here, inside the event handler, rather than an
        // effect keyed on `open`, since only opening (not closing) should
        // clear it.
        setOpen((v) => {
          const next = !v;
          if (next) {
            setQuery("");
            setActive(0);
            setLoadError(false); // a retry shows "Loading search…" again, not the old error
            returnFocusRef.current = document.activeElement as HTMLElement | null;
          }
          return next;
        });
      }
      if (e.key === "Escape") {
        // Marks the key handled so the graph keeps its preview open.
        if (document.querySelector('[aria-label="Search nodes"][role="dialog"]')) e.preventDefault();
        setOpen(false);
      }
    }
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  // Focus has to wait for the dialog to actually be in the DOM, which only
  // an effect after the `open`-gated render can guarantee.
  useEffect(() => {
    if (open) {
      requestAnimationFrame(() => inputRef.current?.focus());
      return;
    }
    // Closed: give focus back to whatever opened the dialog.
    const back = returnFocusRef.current;
    returnFocusRef.current = null;
    if (back && document.contains(back)) back.focus();
  }, [open]);

  useEffect(() => {
    if (!open || fuse) return;
    loadFuse().then(
      (f) => {
        setFuse(f);
        setLoadError(false);
        // Already fetched by loadFuse, so this resolves from the cached promise.
        loadSearchIndex().then((entries) => setSummary({ total: entries.length, counts: countByType(entries.map((e) => e.type)) }), () => {});
      },
      () => setLoadError(true)
    );
  }, [open, fuse]);

  // Arrow keys move the highlight wherever focus is inside the dialog;
  // Enter opens the highlighted result. Tab and Shift+Tab stay inside the dialog.
  function onPanelKeyDown(e: React.KeyboardEvent) {
    if ((e.key === "ArrowDown" || e.key === "ArrowUp") && results.length > 0) {
      e.preventDefault();
      const n = results.length;
      const next = (Math.min(active, n - 1) + (e.key === "ArrowDown" ? 1 : n - 1)) % n;
      setActive(next);
      listRef.current?.querySelector(`#search-result-${next}`)?.scrollIntoView({ block: "nearest" });
      inputRef.current?.focus();
      return;
    }
    if (e.key === "Enter" && results.length > 0 && e.target === inputRef.current) {
      e.preventDefault();
      goTo(results[Math.min(active, results.length - 1)].item.id);
      return;
    }
    if (e.key !== "Tab" || !panelRef.current) return;
    const items = Array.from(
      panelRef.current.querySelectorAll<HTMLElement>("button:not([disabled]), input:not([disabled]), a[href]")
    );
    if (items.length === 0) return;
    const first = items[0];
    const last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) {
      e.preventDefault();
      last.focus();
    } else if (!e.shiftKey && document.activeElement === last) {
      e.preventDefault();
      first.focus();
    }
  }

  function goTo(id: string) {
    setOpen(false);
    // On the graph page, previewing a node in place (like clicking it in the
    // graph) keeps filter/zoom/focus state instead of navigating away.
    if (pathname === "/graph") {
      window.dispatchEvent(new CustomEvent(GRAPH_SELECT_NODE_EVENT, { detail: id }));
      return;
    }
    // Navigating moves focus to the new page, so do not pull it back to the header button.
    returnFocusRef.current = null;
    router.push(`/nodes/${id}`);
  }

  return (
    <>
      <button
        type="button"
        onClick={(e) => {
          setQuery("");
          setActive(0);
          setLoadError(false);
          returnFocusRef.current = e.currentTarget;
          setOpen(true);
        }}
        aria-label="Search nodes"
        aria-haspopup="dialog"
        aria-keyshortcuts="Control+K Meta+K"
        className="flex min-h-8 items-center gap-2 rounded-md border border-border bg-card px-2.5 py-1.5 pointer-coarse:min-h-11 pointer-coarse:min-w-11 pointer-coarse:justify-center text-sm text-muted-ink transition-colors hover:border-forest hover:text-ink"
      >
        <Search className="h-3.5 w-3.5" aria-hidden />
        <span className="hidden sm:inline">Search</span>
        <kbd className="mono rounded border border-border bg-muted-surface px-1.5 py-0.5 text-xs text-muted-ink">
          {mod === "⌘" ? "⌘K" : "Ctrl K"}
        </kbd>
      </button>

      {open && createPortal(
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Search nodes"
          className="fixed inset-0 z-50 flex items-start justify-center bg-black/50 px-4 pt-24"
          onClick={() => setOpen(false)}
        >
          <div
            ref={panelRef}
            className="w-full max-w-lg overflow-hidden rounded-lg border border-border bg-card shadow-lg"
            onClick={(e) => e.stopPropagation()}
            onKeyDown={onPanelKeyDown}
          >
            <div className="flex items-center border-b border-border">
            <input
              ref={inputRef}
              type="search"
              aria-label="Search nodes by title, tag, or id"
              value={query}
              role="combobox"
              aria-expanded={results.length > 0}
              aria-controls="search-results"
              aria-activedescendant={results.length > 0 ? `search-result-${active}` : undefined}
              onChange={(e) => {
                setQuery(e.target.value);
                setActive(0);
              }}
              placeholder="Search nodes by title, tag, or id…"
              className="w-full bg-transparent px-4 py-3 text-sm text-ink placeholder:text-muted-ink focus:outline-none"
            />
            <button
              type="button"
              onClick={() => setOpen(false)}
              aria-label="Close search"
              className="mr-2 flex h-8 w-8 shrink-0 items-center justify-center rounded-md text-muted-ink hover:bg-muted-surface hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
            >
              <X className="h-4 w-4" aria-hidden />
            </button>
            </div>
            {fuse && !query.trim() && summary && (
              <p role="status" className="flex flex-wrap items-center gap-2 px-4 py-3 text-sm text-muted-ink">
                <span>{summary.total} nodes:</span>
                <TypeCountChips counts={summary.counts} />
              </p>
            )}
            {allResults.length > 0 && (
              <p role="status" className="flex flex-wrap items-center gap-2 border-b border-border px-4 py-2 text-xs text-muted-ink">
                <span>
                  {allResults.length === 1 ? "1 match" : `${allResults.length} matches`}
                  {allResults.length > MAX_RESULTS ? `, showing ${MAX_RESULTS} of ${allResults.length}` : ""}:
                </span>
                <TypeCountChips counts={countByType(allResults.map((r) => r.item.type))} />
              </p>
            )}
            <ul ref={listRef} id="search-results" role="listbox" aria-label="Search results" className="max-h-96 overflow-y-auto">
              {loadError && (
                <li role="alert" className="px-4 py-3 text-sm text-destructive">
                  Search could not load. Close and open it again to retry.
                </li>
              )}
              {!fuse && !loadError && query.trim() && (
                <li role="status" className="px-4 py-3 text-sm text-muted-ink">Loading search…</li>
              )}
              {fuse && results.length === 0 && query.trim() && (
                <li role="status" className="px-4 py-3 text-sm text-muted-ink">No matches.</li>
              )}
              {results.map((r, i) => (
                <li key={r.item.id} id={`search-result-${i}`} role="option" aria-selected={i === active}>
                  <button
                    type="button"
                    onClick={() => goTo(r.item.id)}
                    onPointerMove={(e) => {
                      // A resting finger on a trackpad sends tiny moves; only a real
                      // pointer move (or scroll) should take the highlight from the keys.
                      const last = pointerRef.current;
                      if (last && Math.abs(last.x - e.clientX) + Math.abs(last.y - e.clientY) < 3) return;
                      pointerRef.current = { x: e.clientX, y: e.clientY };
                      setActive(i);
                    }}
                    className={`flex min-h-11 w-full items-center gap-2 border-l-2 px-4 py-2.5 text-left text-sm ${
                      i === active ? "border-forest bg-accent-wash" : "border-transparent"
                    }`}
                  >
                    <NodeTypeBadge type={r.item.type} />
                    <span className="truncate">{r.item.title}</span>
                  </button>
                </li>
              ))}
            </ul>
          </div>
        </div>
      ,
        // In full screen only the fullscreen element is painted, so the dialog goes inside it.
        (document.fullscreenElement as HTMLElement | null) ?? document.body
      )}
    </>
  );
}
