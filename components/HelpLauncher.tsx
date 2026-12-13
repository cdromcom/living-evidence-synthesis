"use client";

import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { CircleHelp, X } from "lucide-react";
import Kbd, { shouldIgnoreShortcut, useModKey } from "./Kbd";
import { OPEN_SHORTCUTS_EVENT, ShortcutList } from "./KeyboardShortcuts";

type Tab = "help" | "shortcuts";

/** One tip about the page the reader is on, so the panel starts with what is useful here. */
function pageTip(path: string, mod: string): { title: string; text: string } {
  const id = path.match(/^\/nodes\/([A-Z]+)-/)?.[1];
  if (id === "EVD")
    return {
      title: "On this evidence page",
      text: "Switch between Revised Quote, Original Quote and Original Screenshot to check the wording against the paper.",
    };
  if (id === "SRC")
    return {
      title: "On this source page",
      text: "Click a row in Quality Signals to see its details in the side panel. Drag the panel's left edge to resize it.",
    };
  if (id === "CLM")
    return { title: "On this claim page", text: "Supporting Evidence lists every evidence page that backs this claim." };
  if (id === "QUE")
    return { title: "On this question page", text: "Supported By lists the claims that answer this question, with their evidence." };
  if (id === "CVT")
    return { title: "On this caveat page", text: "Applies To lists the evidence this caveat qualifies." };
  if (path.startsWith("/graph"))
    return {
      title: "On the graph",
      text: "Click a dot to open its page, or Shift-click to preview it. Keys 1 to 5 show or hide each node type.",
    };
  return { title: "Find a page", text: `Press ${mod} K to search every question, claim, evidence, caveat and source.` };
}

const FAQ: { q: string; a: React.ReactNode }[] = [
  {
    q: "What is LIVES?",
    a: "A living synthesis of how accurately, quickly and cost-effectively AI models evaluate scholarly work in benchmarks. Every question, claim, piece of evidence, caveat and source paper has its own page.",
  },
  {
    q: "Who wrote these pages?",
    a: "An AI drafts each page from a paper and a person checks it. A page shows Initial AI draft until a reviewer checks it, then Reviewed.",
  },
  {
    q: "How do the five kinds of page fit together?",
    a: "Evidence supports or refutes claims, claims answer questions, and caveats qualify evidence. Each source page describes one paper.",
  },
  {
    q: "How can I suggest a change?",
    a: (
      <>
        Sign in on any node page to review it, or{" "}
        <a
          href="https://github.com/cdromcom/living-evidence-synthesis/issues"
          target="_blank"
          rel="noopener noreferrer"
          className="text-forest underline underline-offset-2"
        >
          open an issue on GitHub
        </a>
        .
      </>
    ),
  },
];

/**
 * Help button fixed at the bottom right of every page. Click it or press ? to
 * open a small panel with a tip for the current page, short answers and the
 * keyboard shortcuts. Built in-house; no third-party script.
 */
export default function HelpLauncher() {
  const path = usePathname() ?? "/";
  // The path the panel was opened on; it closes when the reader goes to another page.
  const [openOn, setOpenOn] = useState<string | null>(null);
  const open = openOn === path;
  const setOpen = (v: boolean | ((o: boolean) => boolean)) =>
    setOpenOn((cur) => ((typeof v === "function" ? v(cur === path) : v) ? path : null));
  const [tab, setTab] = useState<Tab>("help");
  const [fsHost, setFsHost] = useState<HTMLElement | null>(null);
  const mod = useModKey();
  const panelRef = useRef<HTMLDivElement>(null);
  const buttonRef = useRef<HTMLButtonElement>(null);
  const tip = pageTip(path, mod);

  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (e.key === "?" && !shouldIgnoreShortcut(e)) {
        e.preventDefault();
        setOpen((v) => !v);
      } else if (e.key === "Escape" && open) {
        setOpen(false);
        buttonRef.current?.focus();
      }
    }
    function showShortcuts() {
      setTab("shortcuts");
      setOpen(true);
    }
    function onFs() {
      setFsHost(document.fullscreenElement as HTMLElement | null);
    }
    window.addEventListener("keydown", onKey);
    window.addEventListener(OPEN_SHORTCUTS_EVENT, showShortcuts);
    document.addEventListener("fullscreenchange", onFs);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener(OPEN_SHORTCUTS_EVENT, showShortcuts);
      document.removeEventListener("fullscreenchange", onFs);
    };
  }, [open, path]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (open) requestAnimationFrame(() => panelRef.current?.querySelector<HTMLElement>("[data-autofocus]")?.focus());
  }, [open, tab]);

  const tabClass = (t: Tab) =>
    `rounded-full px-3 py-1 text-xs font-semibold transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest ${
      tab === t ? "bg-muted-surface text-ink" : "text-muted-ink hover:text-ink"
    }`;

  const ui = (
    <div className="lives-help fixed bottom-4 right-4 z-40 flex flex-col items-end gap-3 print:hidden">
      {open && (
        <div
          ref={panelRef}
          role="dialog"
          aria-modal="false"
          aria-labelledby="help-title"
          className="flex max-h-[min(70vh,34rem)] w-[min(22rem,calc(100vw-2rem))] flex-col overflow-hidden rounded-2xl border border-border bg-card text-ink shadow-xl"
        >
          <div className="flex items-center justify-between border-b border-border px-4 py-3">
            <h2 id="help-title" className="text-sm font-semibold">
              Help
            </h2>
            <div className="flex items-center gap-1" role="tablist" aria-label="Help sections">
              <button type="button" role="tab" aria-selected={tab === "help"} onClick={() => setTab("help")} className={tabClass("help")} data-autofocus={tab === "help" ? "" : undefined}>
                FAQ
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={tab === "shortcuts"}
                onClick={() => setTab("shortcuts")}
                data-autofocus={tab === "shortcuts" ? "" : undefined}
                className={tabClass("shortcuts")}
              >
                Shortcuts
              </button>
              <button
                type="button"
                onClick={() => {
                  setOpen(false);
                  buttonRef.current?.focus();
                }}
                aria-label="Close help"
                className="ml-1 flex h-8 w-8 items-center justify-center rounded-full text-muted-ink hover:bg-muted-surface hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
              >
                <X className="h-4 w-4" aria-hidden />
              </button>
            </div>
          </div>
          <div className="overflow-y-auto px-4 py-3" role="tabpanel">
            {tab === "help" ? (
              <>
                <div className="rounded-lg bg-muted-surface px-3 py-2.5">
                  <p className="text-xs font-semibold text-muted-ink">{tip.title}</p>
                  <p className="mt-0.5 text-sm">{tip.text}</p>
                </div>
                <div className="mt-3 divide-y divide-border">
                  {FAQ.map((f) => (
                    <details key={f.q} className="group py-2">
                      <summary className="flex cursor-pointer list-none items-center justify-between gap-3 text-sm font-semibold [&::-webkit-details-marker]:hidden">
                        {f.q}
                        <span aria-hidden className="text-muted-ink transition-transform group-open:rotate-45">
                          +
                        </span>
                      </summary>
                      <p className="mt-1.5 text-sm text-muted-ink">{f.a}</p>
                    </details>
                  ))}
                </div>
                <p className="mt-3 text-sm">
                  <Link href="/about" className="text-forest underline underline-offset-2">
                    About LIVES
                  </Link>
                </p>
              </>
            ) : (
              <ShortcutList mod={mod} />
            )}
          </div>
        </div>
      )}
      <button
        ref={buttonRef}
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        aria-keyshortcuts="?"
        aria-label={open ? "Close help" : "Open help"}
        title="Help (?)"
        className="group relative flex h-11 w-11 items-center justify-center rounded-full bg-forest text-paper shadow-lg transition-transform hover:scale-105 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest"
      >
        {open ? <X className="h-5 w-5" aria-hidden /> : <CircleHelp className="h-6 w-6" aria-hidden />}
        <span className="pointer-events-none absolute right-full mr-2 hidden items-center gap-1.5 whitespace-nowrap rounded-md border border-border bg-card px-2 py-1 text-xs font-semibold text-ink opacity-0 shadow-md transition-opacity group-hover:flex group-hover:opacity-100">
          Help <Kbd>?</Kbd>
        </span>
      </button>
    </div>
  );

  // In full screen only the fullscreen element is painted, so the launcher goes inside it.
  return fsHost ? createPortal(ui, fsHost) : ui;
}
