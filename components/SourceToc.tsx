"use client";

import type { TocItem } from "@/lib/markdown";

/**
 * "On this page", hidden by default (JP, 2026-12-13). A small graph-glyph tab
 * sits at the left edge of the window; moving the mouse onto it, or tabbing
 * into the list, slides the outline in over the margin, and it slides away
 * when the mouse leaves or focus moves on. It overlays the margin, so the
 * reading column never shifts. Only the tab and the open panel take the
 * mouse; the hidden panel lets clicks through to the page. Wide screens only, as before.
 */
export default function SourceToc({ items }: { items: TocItem[] }) {
  if (items.length === 0) return null;

  return (
    <nav aria-label="On this page" className="toc-edge group pointer-events-none fixed left-0 top-28 z-30 hidden lg:flex">
      {/* No vertical or rotated text anywhere on the site (JP, 2026-12-13): the
          handle is a small discourse-graph glyph; the panel's section names are
          the words. Focusing or tapping it opens the panel. */}
      <button
        type="button"
        aria-label="Contents"
        title="On this page"
        onClick={(e) => e.currentTarget.parentElement?.querySelector<HTMLAnchorElement>("a")?.focus()}
        className="pointer-events-auto mt-6 flex self-start rounded-r-md border border-l-0 border-border bg-card px-0.5 py-1.5 text-muted-ink shadow-sm hover:text-ink focus-visible:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest group-hover:text-ink group-focus-within:text-ink"
      >
        <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round">
          <path d="M5 7 L12.5 4 M12.5 4 L19 9.5 M5 7 L8 18 M8 18 L17.5 19 M19 9.5 L17.5 19 M12.5 4 L8 18" />
          <circle cx="5" cy="7" r="2.4" fill="currentColor" stroke="none" />
          <circle cx="12.5" cy="4" r="2.4" fill="currentColor" stroke="none" />
          <circle cx="19" cy="9.5" r="2.4" fill="currentColor" stroke="none" />
          <circle cx="8" cy="18" r="2.4" fill="currentColor" stroke="none" />
          <circle cx="17.5" cy="19" r="2.4" fill="currentColor" stroke="none" />
        </svg>
      </button>
      <div className="pointer-events-none max-h-[calc(100vh-9rem)] w-44 -translate-x-[calc(100%+2rem)] overflow-y-auto rounded-r-lg border border-l-0 border-border bg-card px-4 py-3 opacity-0 shadow-lg transition duration-150 group-hover:pointer-events-auto group-hover:translate-x-0 group-hover:opacity-100 group-focus-within:pointer-events-auto group-focus-within:translate-x-0 group-focus-within:opacity-100 motion-reduce:transition-none">
        <p className="mb-2 text-xs font-semibold text-muted-ink">On this page</p>
        <ol className="space-y-2.5 border-l border-border py-0.5 pl-3">
          {items.map((h) => (
            <li key={h.id} className={h.level === 3 ? "ml-3" : undefined}>
              <a href={`#${h.id}`} className="block text-sm leading-snug text-muted-ink hover:text-forest hover:underline focus-visible:text-forest">
                {h.text}
              </a>
            </li>
          ))}
        </ol>
      </div>
    </nav>
  );
}
