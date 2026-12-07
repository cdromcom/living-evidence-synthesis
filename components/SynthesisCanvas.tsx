"use client";

import { useRef } from "react";

const CANVAS_URL = "https://dg-tldraw-web-view.vercel.app/c/sips2027";

export default function SynthesisCanvas() {
  const frame = useRef<HTMLIFrameElement>(null);

  return (
    <div className="flex" style={{ height: "calc(100dvh - 3.5rem)" }}>
      <iframe
        ref={frame}
        src={CANVAS_URL}
        title="Synthesis canvas"
        allow="fullscreen; clipboard-read; clipboard-write"
        className="h-full min-w-0 flex-1 border-0 bg-card"
      />
      {/* The board's own "i" button explains how to use it. This narrow column puts fullscreen just right of the board's "i" and ">" buttons without covering them. */}
      <div className="flex w-11 shrink-0 justify-center border-l border-border pt-2">
      <button
        type="button"
        aria-label="Fullscreen"
        title="Fullscreen"
        onClick={() => frame.current?.requestFullscreen?.()}
        className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-border bg-card text-ink/80 shadow-sm hover:bg-secondary-surface"
      >
        <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M8 3H5a2 2 0 0 0-2 2v3M16 3h3a2 2 0 0 1 2 2v3M8 21H5a2 2 0 0 1-2-2v-3M16 21h3a2 2 0 0 0 2-2v-3" />
        </svg>
      </button>
      </div>
    </div>
  );
}
