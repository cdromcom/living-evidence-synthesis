import type { TocItem } from "@/lib/markdown";

/**
 * "On this page", hidden by default (JP, 2026-12-13). A thin "Contents" tab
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
      <span
        aria-hidden="true"
        className="pointer-events-auto mt-6 self-start rounded-r-md border border-l-0 border-border bg-card flex w-5 items-center justify-center py-3 text-xs leading-none font-medium text-muted-ink shadow-sm [writing-mode:vertical-rl] group-hover:text-ink group-focus-within:text-ink"
      >
        Contents
      </span>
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
