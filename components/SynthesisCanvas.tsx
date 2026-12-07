"use client";

import { useRef, useState } from "react";

const CANVAS_URL = "https://dg-tldraw-web-view.vercel.app/c/sips2027";

const STEPS = [
  "Drag Questions, Claims, Evidence and Caveats from the right sidebar onto the canvas on the left, then move them around.",
  "Link nodes with the arrow tool in the bottom menu. The same menu has buttons for panning, drawing, erasing, text and sticky notes.",
  "Zoom in and out with your mouse or trackpad. Claim a corner of the canvas for your group’s work.",
  "To change colors, lines, borders and size, use the scribble-shaped square button at the far right of the menu.",
  "Organize the graph in levels. Claims answer Questions. Evidence supports or refutes Claims. Caveats are limits that qualify Evidence.",
];

export default function SynthesisCanvas() {
  const frame = useRef<HTMLIFrameElement>(null);
  const [help, setHelp] = useState(false);

  return (
    <div className="flex flex-col" style={{ height: "calc(100dvh - 3.5rem)" }}>
      <div className="relative flex h-10 shrink-0 items-center justify-end gap-2 border-b border-border px-3">
        <button
          type="button"
          aria-expanded={help}
          aria-controls="synthesis-help"
          onClick={() => setHelp((v) => !v)}
          className="inline-flex h-8 items-center gap-2 rounded-md border border-border px-3 text-sm font-medium hover:bg-secondary-surface"
        >
          <span
            aria-hidden
            className="inline-flex h-5 w-5 items-center justify-center rounded-full border border-current font-heading text-xs italic"
          >
            i
          </span>
          How to use the board
        </button>
        <button
          type="button"
          onClick={() => frame.current?.requestFullscreen?.()}
          className="inline-flex h-8 items-center rounded-md border border-border px-3 text-sm font-medium hover:bg-secondary-surface"
        >
          Fullscreen
        </button>
        {help && (
          <div
            id="synthesis-help"
            role="region"
            aria-label="How to use the board"
            className="absolute right-3 top-11 z-10 w-[min(32rem,calc(100vw-1.5rem))] rounded-md border border-border bg-card p-4 text-sm shadow-lg"
          >
            <ol className="list-decimal space-y-2 pl-5 leading-snug">
              {STEPS.map((s) => (
                <li key={s}>{s}</li>
              ))}
            </ol>
          </div>
        )}
      </div>
      <iframe
        ref={frame}
        src={CANVAS_URL}
        title="Synthesis canvas"
        allow="fullscreen; clipboard-read; clipboard-write"
        className="min-h-0 w-full flex-1 border-0 bg-card"
      />
    </div>
  );
}
