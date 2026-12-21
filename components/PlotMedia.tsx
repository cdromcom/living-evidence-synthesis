"use client";

import { useEffect, useRef, type ReactNode } from "react";
import { enhanceMedia } from "./media-tools";

/**
 * Gives a plot's table the same icon-only Copy, Download and Full screen buttons as the tables and
 * screenshots on node pages (JP, 2026-12-20).
 */
export default function PlotMedia({ children }: { children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => (ref.current ? enhanceMedia(ref.current) : undefined), []);
  return (
    <div ref={ref} className="plot-media">
      {children}
    </div>
  );
}
