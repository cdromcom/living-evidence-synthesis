"use client";

import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { X } from "lucide-react";
import Kbd, { shouldIgnoreShortcut, useModKey } from "./Kbd";

/** Dispatched by the "? Shortcuts" hints to open the panel. */
export const OPEN_SHORTCUTS_EVENT = "lives:open-shortcuts";

type Row = { keys: string[]; label: string; click?: boolean };

function sectionsFor(mod: string): { title: string; rows: Row[] }[] {
  return [
    {
      title: "Anywhere",
      rows: [
        { keys: [mod, "K"], label: "Search nodes" },
        { keys: ["?"], label: "Keyboard shortcuts" },
        { keys: ["Esc"], label: "Close a dialog or preview" },
      ],
    },
    {
      title: "Graph",
      rows: [
        { keys: ["F"], label: "Fit to view" },
        { keys: ["Shift", "F"], label: "Full screen" },
        { keys: ["R"], label: "Reset filters" },
        { keys: ["1"], label: "Show or hide Questions" },
        { keys: ["2"], label: "Show or hide Claims" },
        { keys: ["3"], label: "Show or hide Evidence" },
        { keys: ["4"], label: "Show or hide Caveats" },
        { keys: ["5"], label: "Show or hide Sources" },
        { keys: [], click: true, label: "Open a node's page" },
        { keys: [mod], click: true, label: "Open it in a new tab" },
        { keys: ["Shift"], click: true, label: "Preview it in the panel" },
      ],
    },
  ];
}

/** Sitewide "?" panel listing every keyboard shortcut. Mounted once in the root layout. */
export default function KeyboardShortcuts() {
  const [open, setOpen] = useState(false);
  const mod = useModKey();
  const sections = sectionsFor(mod);
  const panelRef = useRef<HTMLDivElement>(null);
  const returnFocusRef = useRef<HTMLElement | null>(null);

  useEffect(() => {
    function show() {
      returnFocusRef.current = document.activeElement as HTMLElement | null;
      setOpen(true);
    }
    function onKey(e: KeyboardEvent) {
      if (e.key === "?" && !shouldIgnoreShortcut(e)) {
        e.preventDefault();
        show();
      }
    }
    window.addEventListener("keydown", onKey);
    window.addEventListener(OPEN_SHORTCUTS_EVENT, show);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener(OPEN_SHORTCUTS_EVENT, show);
    };
  }, []);

  useEffect(() => {
    if (open) {
      requestAnimationFrame(() => panelRef.current?.querySelector<HTMLElement>("button")?.focus());
      return;
    }
    const back = returnFocusRef.current;
    returnFocusRef.current = null;
    if (back && document.contains(back)) back.focus();
  }, [open]);

  if (!open) return null;

  function onPanelKeyDown(e: React.KeyboardEvent) {
    if (e.key === "Escape") {
      e.preventDefault();
      setOpen(false);
    } else if (e.key === "Tab") {
      // Only one focusable control: keep focus on it.
      e.preventDefault();
    }
  }

  // In full screen only the fullscreen element is painted, so the panel goes inside it.
  const host = (document.fullscreenElement as HTMLElement | null) ?? document.body;
  return createPortal(
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby="shortcuts-title"
      className="fixed inset-0 z-50 flex items-start justify-center bg-black/50 px-4 pt-20"
      onClick={() => setOpen(false)}
    >
      <div
        ref={panelRef}
        onKeyDown={onPanelKeyDown}
        onClick={(e) => e.stopPropagation()}
        className="max-h-[80vh] w-full max-w-sm overflow-y-auto rounded-lg border border-border bg-card p-4 text-ink shadow-lg"
      >
        <div className="flex items-center justify-between">
          <h2 id="shortcuts-title" className="text-sm font-semibold">Keyboard shortcuts</h2>
          <button
            type="button"
            onClick={() => setOpen(false)}
            aria-label="Close keyboard shortcuts"
            className="flex h-8 w-8 items-center justify-center rounded-md text-muted-ink hover:bg-muted-surface hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
          >
            <X className="h-4 w-4" aria-hidden />
          </button>
        </div>
        {sections.map((s) => (
          <section key={s.title} className="mt-3">
            <h3 className="text-xs font-semibold text-muted-ink">{s.title}</h3>
            <dl className="mt-1 space-y-1.5">
              {s.rows.map((r) => (
                <div key={r.label} className="flex items-center justify-between gap-4 text-sm">
                  <dt>{r.label}</dt>
                  <dd className="flex shrink-0 items-center gap-1">
                    {r.keys.map((k) => (
                      <Kbd key={k}>{k}</Kbd>
                    ))}
                    {r.click && <span className="text-muted-ink">{r.keys.length ? "+ click" : "Click"}</span>}
                  </dd>
                </div>
              ))}
            </dl>
          </section>
        ))}
      </div>
    </div>,
    host
  );
}

/** The small "? Shortcuts" hint that opens the panel. */
export function ShortcutsHint({ className }: { className?: string }) {
  return (
    <button
      type="button"
      onClick={() => window.dispatchEvent(new Event(OPEN_SHORTCUTS_EVENT))}
      aria-keyshortcuts="?"
      className={`inline-flex items-center gap-1.5 text-muted-ink transition-colors hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest ${className ?? ""}`}
    >
      <Kbd>?</Kbd>
      Shortcuts
    </button>
  );
}
