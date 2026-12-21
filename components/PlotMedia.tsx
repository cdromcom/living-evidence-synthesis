"use client";

import { useEffect, useRef, type ReactNode } from "react";
import { enhanceMedia } from "./media-tools";

/**
 * Gives a plot's table the same icon-only Copy, Download and Full screen buttons as the tables and
 * screenshots on node pages (JP, 2026-12-20).
 */
export default function PlotMedia({ children }: { children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!ref.current) return;
    const cleanup = enhanceMedia(ref.current);
    // The short title sits in the toolbar row, its foot level with the icons' bottom edge, just above the top rule
    // (JP, 2026-12-21). A copy goes there so React keeps its own node; the original stays for screen readers.
    for (const t of Array.from(ref.current.querySelectorAll<HTMLElement>("[data-plot-title]"))) {
      const bar = t.nextElementSibling?.querySelector<HTMLElement>(".media-fig > .media-toolbar");
      if (!bar || bar.querySelector(".plot-title-bar")) continue;
      const shown = document.createElement("p");
      shown.className = "plot-title-bar text-sm font-medium text-ink";
      shown.setAttribute("aria-hidden", "true");
      shown.textContent = t.textContent;
      bar.prepend(shown);
    }
    return cleanup;
  }, []);
  return (
    <div ref={ref} className="plot-media">
      {children}
    </div>
  );
}
