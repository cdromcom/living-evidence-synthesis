"use client";

import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, useSyncExternalStore } from "react";
import { SignalDetailBody } from "@/components/QualitySignalDetail";
import { X } from "lucide-react";
import Kbd from "@/components/Kbd";
import type { RowDetail } from "@/lib/qualitySignalDetail";
import type { RailTable } from "@/lib/markdown";
import { OPEN_SHOT_EVENT, type ShotDetail } from "@/components/grounding-shot";
import { enhanceMedia } from "@/components/media-tools";

/** One Quality signals row, as the sidebar shows it. */
export type RailRow = {
  key: string;
  label: string;
  status: string;
  /** Tailwind class of the row's tone dot, when it has one. */
  dot?: string;
  description?: string;
  /** Link to the row's table entry, e.g. "/nodes/SRC-028#qa-data-leakage". */
  href?: string;
  signalIds?: string[];
  detail?: RowDetail;
};

type Panel =
  | { kind: "row"; row: RailRow; trigger: HTMLElement | null }
  | { kind: "tables"; target: string; trigger: HTMLElement | null }
  | { kind: "shot"; label: string; html: string; trigger: HTMLElement | null };

type RailApi = { selectedKey: string | null; openRow: (row: RailRow, trigger: HTMLElement | null) => void };

const RailContext = createContext<RailApi | null>(null);

/** The sidebar API for Quality signals rows; null outside a node page. */
export function useRail(): RailApi | null {
  return useContext(RailContext);
}

const MIN = 256; // 16rem
const READING_MIN = 448; // 28rem left for the reading column
const STEP = 32;
const STORE = "lives-rail-width";
const NARROW = "(max-width: 63.99rem)"; // below Tailwind lg

/** Rows of the three tables, found by id, with the table's column names. */
function indexTables(tables: RailTable[]) {
  const rows = new Map<string, { table: string; tableId: string; cells: { name: string; html: string }[] }>();
  const ids = new Map<string, string>();
  if (typeof DOMParser === "undefined") return { rows, ids };
  for (const t of tables) {
    const doc = new DOMParser().parseFromString(`<div>${t.html}</div>`, "text/html");
    doc.querySelectorAll("[id]").forEach((el) => ids.set(el.id, t.id));
    doc.querySelectorAll("tr[id]").forEach((tr) => {
      const head = [...(tr.closest("table")?.querySelectorAll("thead th") ?? [])].map((th) => th.textContent?.trim() ?? "");
      const cells = [...tr.querySelectorAll("td")].map((td, i) => ({ name: head[i] ?? "", html: td.innerHTML }));
      rows.set(tr.id, { table: t.title, tableId: t.id, cells });
    });
  }
  return { rows, ids };
}

/**
 * The node page's two columns: the reading column and the right sidebar.
 * The sidebar normally shows the Review box and Linked nodes. A click on a
 * Quality signals row, or a link to one of the appraisal tables, turns it into
 * a panel with that row's detail and the full tables (JP, 2026-12-13). Its
 * width can be dragged from its left edge, and below the lg breakpoint the
 * panel opens as a bottom sheet.
 */
export default function NodeLayout({
  children,
  rail,
  tables,
}: {
  children: React.ReactNode;
  rail: React.ReactNode;
  tables: RailTable[];
}) {
  const [panel, setPanel] = useState<Panel | null>(null);
  const [width, setWidth] = useState(MIN);
  const [maxWidth, setMaxWidth] = useState(MIN);
  const gridRef = useRef<HTMLDivElement>(null);
  const mainRef = useRef<HTMLDivElement>(null);
  const asideRef = useRef<HTMLElement>(null);
  const closeRef = useRef<HTMLButtonElement>(null);
  const bodyRef = useRef<HTMLDivElement>(null);
  // Parsed in the browser only; nothing renders from it before the panel opens.
  const index = useMemo(() => (typeof window === "undefined" ? null : indexTables(tables)), [tables]);

  // Width: the largest that still leaves the reading column 28rem.
  useEffect(() => {
    const grid = gridRef.current;
    if (!grid) return;
    let first = true;
    // ResizeObserver calls this once on observe, then on every resize.
    const ro = new ResizeObserver(() => {
      setMaxWidth(Math.max(MIN, grid.clientWidth - READING_MIN - 48));
      if (first) {
        first = false;
        const saved = Number(localStorage.getItem(STORE));
        if (saved >= MIN) setWidth(saved);
      }
    });
    ro.observe(grid);
    return () => ro.disconnect();
  }, []);
  // A screenshot needs room: the sidebar widens to at least 30rem while one is open.
  const base = Math.min(Math.max(width, MIN), maxWidth);
  const shown = panel?.kind === "shot" ? Math.min(Math.max(base, 480), maxWidth) : base;
  const setAndStore = useCallback((w: number) => {
    setWidth(w);
    localStorage.setItem(STORE, String(Math.round(w)));
  }, []);

  const openRow = useCallback((row: RailRow, trigger: HTMLElement | null) => setPanel({ kind: "row", row, trigger }), []);
  // Focus goes back to what opened the panel (a row or a link), or to the
  // reading column when it was opened from the address bar.
  const close = useCallback(() => {
    const back = panel?.trigger ?? document.getElementById("main-content");
    setPanel(null);
    back?.focus({ preventScroll: true });
  }, [panel]);

  // Esc closes the panel from anywhere on the page, not only from inside it.
  useEffect(() => {
    if (!panel) return;
    function onKey(e: KeyboardEvent) {
      if (e.key !== "Escape" || e.defaultPrevented) return;
      if (document.querySelector('[role="dialog"][aria-modal="true"]:not([aria-label^="Quality"])')) return;
      e.preventDefault();
      close();
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [panel, close]);

  // Below lg the panel is a modal bottom sheet.
  const narrow = useSyncExternalStore(
    (cb) => {
      const mq = window.matchMedia(NARROW);
      mq.addEventListener("change", cb);
      return () => mq.removeEventListener("change", cb);
    },
    () => window.matchMedia(NARROW).matches,
    () => false
  );
  const sheet = narrow && panel !== null;
  useEffect(() => {
    if (!sheet) return;
    const prev = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = prev;
    };
  }, [sheet]);

  // Links to a table or a table row (#tripod-llm-reporting, #qa-data-leakage)
  // open the sidebar on that table, on page load and on click.
  useEffect(() => {
    if (!index) return;
    const owns = (id: string) => tables.some((t) => t.id === id) || index.ids.has(id);
    const fromHash = () => {
      const id = decodeURIComponent(location.hash.slice(1));
      if (id && owns(id)) setPanel({ kind: "tables", target: id, trigger: null });
    };
    fromHash();
    const onClick = (e: MouseEvent) => {
      const a = (e.target as Element | null)?.closest?.("a[href]");
      if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey) return;
      const url = new URL((a as HTMLAnchorElement).href);
      const id = decodeURIComponent(url.hash.slice(1));
      if (url.pathname !== location.pathname || !id || !owns(id)) return;
      e.preventDefault();
      history.replaceState(null, "", `#${id}`);
      setPanel({ kind: "tables", target: id, trigger: a as HTMLElement });
    };
    window.addEventListener("hashchange", fromHash);
    document.addEventListener("click", onClick);
    return () => {
      window.removeEventListener("hashchange", fromHash);
      document.removeEventListener("click", onClick);
    };
  }, [index, tables]);

  // A camera button on the page opens its grounding screenshot here.
  useEffect(() => {
    const onShot = (e: Event) => {
      const d = (e as CustomEvent<ShotDetail>).detail;
      setPanel({ kind: "shot", label: d.label, html: d.html, trigger: d.trigger });
    };
    window.addEventListener(OPEN_SHOT_EVENT, onShot);
    return () => window.removeEventListener(OPEN_SHOT_EVENT, onShot);
  }, []);

  // Tables that start below the end of the sidebar's content widen into the
  // empty sidebar column (design pass, 2026-12-13). Not while a panel is open
  // (it stays on screen as you scroll) and not below lg (one column).
  const panelOpen = panel !== null;
  useEffect(() => {
    const main = mainRef.current;
    const aside = asideRef.current;
    if (!main || !aside) return;
    let raf = 0;
    const update = () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const wide = !panelOpen && !window.matchMedia(NARROW).matches;
        const a = aside.getBoundingClientRect();
        main.style.setProperty("--breakout", `${Math.max(0, a.right - main.getBoundingClientRect().right)}px`);
        const clear = a.bottom + 24;
        main.querySelectorAll<HTMLElement>(".prose-node .media-table").forEach((fig) => {
          const free = wide && !fig.closest(".callout, .about-node-body, details.provenance-quiet") && fig.getBoundingClientRect().top > clear;
          fig.classList.toggle("is-wide", free);
        });
      });
    };
    // Main resizes when a section opens or closes; the sidebar when Linked nodes open.
    const ro = new ResizeObserver(update);
    ro.observe(main);
    ro.observe(aside);
    return () => {
      ro.disconnect();
      cancelAnimationFrame(raf);
    };
  }, [panelOpen]);

  // Full screen, Copy and Download under the screenshot in the panel.
  const shotRef = useRef<HTMLDivElement>(null);
  const shotHtml = panel?.kind === "shot" ? panel.html : null;
  useEffect(() => {
    if (!shotHtml || !shotRef.current) return;
    return enhanceMedia(shotRef.current);
  }, [shotHtml]);

  // On open: focus the close button, open and show the targeted table row.
  useEffect(() => {
    if (!panel) return;
    closeRef.current?.focus({ preventScroll: true });
    const el = panel.kind === "tables" ? document.getElementById(panel.target) : null;
    const body = bodyRef.current;
    if (el && body) {
      for (let d = el.closest("details"); d; d = d.parentElement?.closest("details") ?? null) d.open = true;
      el.classList.add("rail-target");
      // Scroll the sidebar only, not the page.
      const offset = el.getBoundingClientRect().top - body.getBoundingClientRect().top;
      body.scrollTop += offset - body.clientHeight / 3;
    } else {
      body?.scrollTo({ top: 0 });
    }
    return () => el?.classList.remove("rail-target");
  }, [panel]);

  // Escape (when focus is in the panel) closes it; on phones Tab stays in the sheet.
  const onPanelKey = (e: React.KeyboardEvent<HTMLDivElement>) => {
    if (e.key === "Escape" && !e.defaultPrevented) {
      e.preventDefault();
      close();
    } else if (e.key === "Tab" && sheet) {
      const items = [...e.currentTarget.querySelectorAll<HTMLElement>('a[href], button:not([disabled]), summary, [tabindex]:not([tabindex="-1"])')].filter(
        (x) => x.checkVisibility()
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
  };

  // Drag the left edge to resize; double-click resets.
  const onPointerDown = (e: React.PointerEvent<HTMLDivElement>) => {
    e.preventDefault();
    const handle = e.currentTarget;
    const right = (handle.parentElement as HTMLElement).getBoundingClientRect().right;
    handle.setPointerCapture(e.pointerId);
    const startX = e.clientX;
    let moved = false;
    const at = (x: number) => Math.min(Math.max(right - x, MIN), maxWidth);
    const move = (ev: PointerEvent) => {
      moved ||= Math.abs(ev.clientX - startX) > 2;
      if (moved) setWidth(at(ev.clientX));
    };
    const up = (ev: PointerEvent) => {
      handle.removeEventListener("pointermove", move);
      handle.removeEventListener("pointerup", up);
      handle.removeEventListener("pointercancel", up);
      // A click without a drag (e.g. half of a double-click) changes nothing.
      if (moved) setAndStore(at(ev.clientX));
    };
    handle.addEventListener("pointermove", move);
    handle.addEventListener("pointerup", up);
    handle.addEventListener("pointercancel", up);
  };
  const onKeyDown = (e: React.KeyboardEvent) => {
    const d = { ArrowLeft: STEP, ArrowRight: -STEP, Home: maxWidth, End: -maxWidth }[e.key];
    if (d === undefined) return;
    e.preventDefault();
    setAndStore(Math.min(Math.max(shown + d, MIN), maxWidth));
  };

  const api = useMemo<RailApi>(
    () => ({ selectedKey: panel?.kind === "row" ? panel.row.key : null, openRow }),
    [panel, openRow]
  );

  const row = panel?.kind === "row" ? panel.row : null;
  const shot = panel?.kind === "shot" ? panel : null;
  const matches = useMemo(() => {
    if (!row || !index) return [];
    const ids = new Set<string>();
    const hash = row.href?.split("#")[1];
    if (hash) ids.add(hash);
    for (const s of row.signalIds ?? []) ids.add(`qa-${s}`);
    return [...ids].flatMap((id) => {
      const r = index.rows.get(id);
      return r ? [{ id, ...r }] : [];
    });
  }, [row, index]);

  return (
    <RailContext.Provider value={api}>
      <div
        ref={gridRef}
        style={{ "--rail-w": `${shown}px` } as React.CSSProperties}
        className="grid grid-cols-[minmax(0,1fr)] gap-x-12 gap-y-10 lg:grid-cols-[minmax(0,1fr)_var(--rail-w)] lg:items-start"
      >
        {/* The reading column takes all the width the sidebar leaves (was a
            fixed 44rem): tables and figures use it, while running text keeps
            its 40rem measure (globals.css, --measure). */}
        <div ref={mainRef} className="min-w-0">
          {children}
          {/* Printing keeps the three tables at the end of the page (without ids, so links still find the sidebar copy). */}
          {tables.length > 0 && (
            <div className="prose-node hidden print:block">
              {tables.map((t) => (
                <section key={t.id}>
                  <h2>{t.title}</h2>
                  <div dangerouslySetInnerHTML={{ __html: t.html.replace(/ id="[^"]*"/g, "") }} />
                </section>
              ))}
            </div>
          )}
        </div>
        <aside ref={asideRef} aria-label="Review and linked nodes" className={`relative min-w-0 ${panel ? "lg:sticky lg:top-4" : ""}`}>
          <div
            role="separator"
            aria-orientation="vertical"
            aria-label="Resize the sidebar"
            aria-valuemin={MIN}
            aria-valuemax={maxWidth}
            aria-valuenow={Math.round(shown)}
            tabIndex={0}
            title="Drag to resize; double-click to reset"
            onPointerDown={onPointerDown}
            onDoubleClick={() => setAndStore(MIN)}
            onKeyDown={onKeyDown}
            className="group/edge absolute -left-4 top-0 hidden h-full w-3 cursor-col-resize touch-none justify-center outline-none lg:flex"
          >
            <span className="h-full w-0.5 rounded-full bg-transparent transition-colors group-hover/edge:bg-ink/30 group-focus-visible/edge:bg-forest group-active/edge:bg-forest" />
          </div>
          <div className={panel ? "space-y-8 lg:hidden" : "space-y-8"}>{rail}</div>
          {sheet && (
            <button
              type="button"
              aria-label="Close the panel"
              tabIndex={-1}
              onClick={close}
              className="fixed inset-0 z-40 cursor-default bg-black/30"
            />
          )}
          {panel && (
            <div
              role={sheet ? "dialog" : "region"}
              aria-modal={sheet || undefined}
              onKeyDown={onPanelKey}
              aria-label={shot ? shot.label : row ? `Quality signal: ${row.label}` : "Quality tables"}
              className="text-sm leading-snug max-lg:fixed max-lg:inset-x-0 max-lg:bottom-0 max-lg:z-50 max-lg:max-h-[85dvh] max-lg:overflow-y-auto max-lg:rounded-t-xl max-lg:border-t max-lg:border-border max-lg:bg-paper max-lg:px-4 max-lg:pb-6 max-lg:shadow-2xl lg:max-h-[calc(100vh-2rem)] lg:overflow-y-auto"
              ref={bodyRef}
            >
              <div className="sticky top-0 z-10 flex items-start justify-between gap-3 border-b border-border bg-paper py-3">
                <h2 className="type-panel font-semibold">{shot ? shot.label.replace(/^Grounding screenshot:?\s*/i, "Screenshot: ") : row ? row.label : "Quality tables"}</h2>
                <button
                  ref={closeRef}
                  type="button"
                  onClick={close}
                  aria-label="Close panel"
                  aria-keyshortcuts="Escape"
                  title="Close (Esc)"
                  className="flex shrink-0 items-center gap-1 rounded-md p-1 text-muted-ink hover:bg-muted-surface hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
                >
                  <X className="h-4 w-4" aria-hidden />
                  <Kbd className="hidden lg:inline">Esc</Kbd>
                </button>
              </div>
              {row && (
                <div className="pt-3">
                  <p className="flex items-baseline gap-2">
                    {row.dot && <span aria-hidden className={`h-[7px] w-[7px] shrink-0 rounded-full ${row.dot}`} />}
                    <span>
                      Rating: <strong className="font-semibold">{row.status}</strong>
                    </span>
                  </p>
                  {row.description && <p className="mt-1 text-muted-ink">{row.description}</p>}
                  {row.detail && (
                    <div className="mt-4">
                      <SignalDetailBody detail={row.detail} />
                    </div>
                  )}
                  {matches.map((m) => (
                    <section key={m.id} className="mt-5 rounded-md border border-border bg-card p-3" aria-label={`${m.table} row`}>
                      <h3 className="type-label">{m.table}</h3>
                      <dl className="mt-1 space-y-1.5">
                        {m.cells.map((c, i) => (
                          <div key={i}>
                            {c.name && <dt className="text-xs text-muted-ink">{c.name}</dt>}
                            <dd className="prose-node prose-rail" dangerouslySetInnerHTML={{ __html: c.html }} />
                          </div>
                        ))}
                      </dl>
                    </section>
                  ))}
                </div>
              )}
              {shot && (
                <div ref={shotRef} key={shot.html} className="callout-grounding shot-panel prose-node prose-rail pt-3" dangerouslySetInnerHTML={{ __html: shot.html }} />
              )}
              {tables.length > 0 && !shot && (
                // Right padding keeps the last column clear of an overlay scrollbar (macOS).
                <div className="mt-6 lg:pr-4">
                  <h3 className="type-label">Full tables</h3>
                  {tables.map((t) => (
                    <details key={t.id} id={t.id} className="rail-table border-t border-border">
                      <summary className="cursor-pointer py-2 font-semibold">{t.title}</summary>
                      <div className="prose-node prose-rail overflow-x-auto pb-3" dangerouslySetInnerHTML={{ __html: t.html }} />
                    </details>
                  ))}
                </div>
              )}
            </div>
          )}
        </aside>
      </div>
    </RailContext.Provider>
  );
}
