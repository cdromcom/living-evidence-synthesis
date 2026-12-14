"use client";

import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { usePathname } from "next/navigation";
import { CircleHelp, X } from "lucide-react";
import Kbd, { shouldIgnoreShortcut, useModKey } from "./Kbd";
import { OPEN_SHORTCUTS_EVENT, ShortcutList } from "./KeyboardShortcuts";

type Tab = "help" | "shortcuts" | "contact";

const CONTACT_EMAIL = "patel93@hey.com";
const TOPICS = ["Question", "Bug", "Correction", "Other"] as const;

/** A mailto: link with the form's fields; the reader's own email app sends it. */
export function contactHref(f: { name: string; email: string; topic: string; message: string; page: string }): string {
  const body = [
    `Name: ${f.name.trim() || "(not given)"}`,
    `Email: ${f.email.trim() || "(not given)"}`,
    `Topic: ${f.topic}`,
    `Page: ${f.page}`,
    "",
    f.message.trim(),
  ].join("\n");
  return `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(`[LIVES] ${f.topic}`)}&body=${encodeURIComponent(body)}`;
}

const FIELD_CLASS =
  "mt-1 w-full rounded-md border border-border bg-paper px-2 py-1.5 text-sm text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest";

/** Contact tab: no backend; "Send email" opens the reader's email app with the message filled in. */
function ContactForm() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [topic, setTopic] = useState<string>(TOPICS[0]);
  const [message, setMessage] = useState("");
  const [missing, setMissing] = useState(false);
  const messageRef = useRef<HTMLTextAreaElement>(null);
  const href = contactHref({ name, email, topic, message, page: window.location.href });
  return (
    <div className="space-y-2.5">
      <label className="block text-xs font-semibold text-muted-ink">
        Name (optional)
        <input data-autofocus="" type="text" autoComplete="name" value={name} onChange={(e) => setName(e.target.value)} className={FIELD_CLASS} />
      </label>
      <label className="block text-xs font-semibold text-muted-ink">
        Your email (optional)
        <input type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} className={FIELD_CLASS} />
      </label>
      <label className="block text-xs font-semibold text-muted-ink">
        Topic
        <select value={topic} onChange={(e) => setTopic(e.target.value)} className={FIELD_CLASS}>
          {TOPICS.map((t) => (
            <option key={t}>{t}</option>
          ))}
        </select>
      </label>
      <label className="block text-xs font-semibold text-muted-ink">
        Message (required)
        <textarea
          ref={messageRef}
          required
          rows={4}
          value={message}
          onChange={(e) => {
            setMessage(e.target.value);
            if (e.target.value.trim()) setMissing(false);
          }}
          aria-invalid={missing}
          aria-describedby={missing ? "contact-missing" : undefined}
          className={FIELD_CLASS}
        />
      </label>
      {missing && (
        <p id="contact-missing" className="text-xs font-semibold text-red-700 dark:text-red-400">
          Write a message first.
        </p>
      )}
      <div className="space-y-1.5 pt-1">
        <a
          href={href}
          onClick={(e) => {
            if (message.trim()) return;
            e.preventDefault();
            setMissing(true);
            messageRef.current?.focus();
          }}
          className="inline-block whitespace-nowrap rounded-full bg-forest px-4 py-1.5 text-sm font-semibold text-paper hover:opacity-90 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-forest"
        >
          Send email
        </a>
        <p className="text-xs text-muted-ink">Opens your email app, addressed to {CONTACT_EMAIL}.</p>
      </div>
    </div>
  );
}

/** One tip about the page the reader is on, so the panel starts with what is useful here. */
function pageTip(path: string, mod: string): { title: string; text: string } {
  const id = path.match(/^\/nodes\/([A-Z]+)-/)?.[1];
  if (id === "EVD")
    return {
      title: "On this evidence page",
      text: "Switch between Paraphrased Quote, Original Quote, and Original Screenshot to check the wording against the paper.",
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
  return { title: "Find a page", text: `Press ${mod} K to search every question, claim, evidence, caveat, and source.` };
}

const FAQ: { q: string; a: React.ReactNode }[] = [
  {
    q: "What is LIVES?",
    a: "A living synthesis of how accurately, quickly, and cost-effectively AI models evaluate scholarly work in benchmarks. Every question, claim, piece of evidence, caveat, and source paper has its own page.",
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
        Use the Contact tab, sign in on any node page to review it, or{" "}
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

  // On /graph at desktop widths the panel opens over the right-hand filter
  // panel, never over the graph: it takes that panel's width (JP, 2026-12-13).
  const [sideWidth, setSideWidth] = useState<number | null>(null);
  useEffect(() => {
    if (!open || !path.startsWith("/graph")) return;
    const aside = document.getElementById("graph-panel");
    if (!aside) return;
    const measure = () => {
      const r = aside.getBoundingClientRect();
      // Below lg the panel is hidden or covers the whole canvas; keep the default.
      setSideWidth(r.width > 0 && r.left > 0 ? Math.round(window.innerWidth - r.left - 20) : null);
    };
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(aside);
    window.addEventListener("resize", measure);
    return () => {
      ro.disconnect();
      window.removeEventListener("resize", measure);
    };
  }, [open, path]);
  const onGraph = path.startsWith("/graph") && sideWidth !== null;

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
    `rounded-full px-2.5 py-1 text-xs font-semibold transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest ${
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
          style={onGraph ? { width: sideWidth! } : undefined}
          className="flex max-h-[calc(100dvh-9rem)] w-[min(22rem,calc(100vw-2rem))] flex-col overflow-hidden rounded-2xl border border-border bg-card text-ink shadow-xl"
        >
          <div className="flex items-center justify-between border-b border-border px-3 py-2">
            <h2 id="help-title" className="sr-only">
              Help
            </h2>
            <div className="flex items-center gap-0.5" role="tablist" aria-label="Help sections">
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
                role="tab"
                aria-selected={tab === "contact"}
                onClick={() => setTab("contact")}
                className={tabClass("contact")}
              >
                Contact
              </button>
              <button
                type="button"
                onClick={() => {
                  setOpen(false);
                  buttonRef.current?.focus();
                }}
                aria-label="Close help"
                className="ml-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full text-muted-ink hover:bg-muted-surface hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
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
              </>
            ) : tab === "shortcuts" ? (
              <ShortcutList mod={mod} path={path} />
            ) : (
              <ContactForm />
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
