"use client";

import { useEffect, useRef } from "react";
import { enhanceMedia } from "./media-tools";

const EXPAND_ICON =
  '<path d="M8 3H5a2 2 0 0 0-2 2v3M16 3h3a2 2 0 0 1 2 2v3M8 21H5a2 2 0 0 1-2-2v-3M16 21h3a2 2 0 0 0 2-2v-3"/>';
const COLLAPSE_ICON =
  '<path d="M3 8V5a2 2 0 0 1 2-2h3M21 8V5a2 2 0 0 0-2-2h-3M3 16v3a2 2 0 0 0 2 2h3M21 16v3a2 2 0 0 1-2 2h-3"/>';
const FIT_ICON =
  '<rect x="3.5" y="3.5" width="17" height="17" rx="1.5"/><path d="M9 15l-3 3m0 0v-3m0 3h3M15 9l3-3m0 0h-3m3 0v3"/>';

function iconSvg(path: string): string {
  return (
    '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" ' +
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    path +
    "</svg>"
  );
}

/**
 * Wraps a rendered `.mermaid` block in a figure with a small toolbar: a
 * "fit to view" toggle (the diagram's native size is often wider than the
 * article column, so the default is a horizontal scroll — this scales it
 * down to see the whole shape at once) and a full screen toggle (for reading
 * the labels back at full size after fitting). The plotting area itself is
 * also a full screen toggle, so a reader doesn't have to aim for the button.
 */
function wrapWithToolbar(block: HTMLDivElement) {
  if (block.closest(".mermaid-figure")) return;
  const figure = document.createElement("div");
  figure.className = "mermaid-figure";

  const toolbar = document.createElement("div");
  toolbar.className = "mermaid-toolbar";

  const fitBtn = document.createElement("button");
  fitBtn.type = "button";
  fitBtn.className = "mermaid-btn";
  fitBtn.innerHTML = `${iconSvg(FIT_ICON)}<span>Fit to view</span>`;
  fitBtn.setAttribute("aria-pressed", "false");
  const setFit = (fitted: boolean) => {
    figure.classList.toggle("is-fit", fitted);
    fitBtn.setAttribute("aria-pressed", String(fitted));
    fitBtn.querySelector("span")!.textContent = fitted ? "Actual size" : "Fit to view";
  };
  fitBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    setFit(!figure.classList.contains("is-fit"));
  });

  const fullscreenBtn = document.createElement("button");
  fullscreenBtn.type = "button";
  fullscreenBtn.className = "mermaid-btn";
  fullscreenBtn.innerHTML = `${iconSvg(EXPAND_ICON)}<span>Full screen</span>`;
  const toggleFullscreen = () => {
    if (document.fullscreenElement === figure) {
      document.exitFullscreen();
    } else {
      figure.requestFullscreen?.();
    }
  };
  fullscreenBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    toggleFullscreen();
  });
  // The plotting area itself also opens/closes full screen on click — a
  // diagram big enough to want full screen for is reason enough to make the
  // whole thing the click target, not just the small toolbar button.
  block.addEventListener("click", toggleFullscreen);
  figure.addEventListener("fullscreenchange", () => {
    const active = document.fullscreenElement === figure;
    fullscreenBtn.innerHTML = `${iconSvg(active ? COLLAPSE_ICON : EXPAND_ICON)}<span>${
      active ? "Exit full screen" : "Full screen"
    }</span>`;
    figure.classList.toggle("is-fullscreen", active);
    // Entering full screen defaults to Fit to view — the diagram's native
    // size assumes a narrow article column, so at full-viewport scale that
    // reads as one small corner of a mostly-empty screen until scaled up.
    if (active && !figure.classList.contains("is-fit")) setFit(true);
  });

  toolbar.append(fitBtn, fullscreenBtn);
  block.replaceWith(figure);
  figure.append(toolbar, block);
}

/**
 * A grounding screenshot box that follows a node link line (a list or a
 * paragraph) becomes a small round camera button at the end of that line
 * (JP, 2026-12-13); clicking it opens the screenshot and its details below.
 * The line may sit inside a quote or note box. Boxes after a table stay where
 * they are: the table's toolbar opens them.
 */
/** The last line of text in a list, paragraph, quote or note box, or null (a table, figure or anything else). */
function lastLine(el: Element | null): Element | null {
  if (!el) return null;
  if (el.tagName === "P" || el.tagName === "LI") return el;
  if (el.tagName === "UL" || el.tagName === "OL") return el.lastElementChild;
  if (el.tagName === "BLOCKQUOTE") return lastLine(el.lastElementChild);
  if (el.classList.contains("callout")) return lastLine(el.querySelector(":scope > .callout-body")?.lastElementChild ?? null);
  return null;
}

function attachGroundingCameras(root: HTMLElement) {
  root.querySelectorAll<HTMLDetailsElement>("details.callout-grounding:not(.grounding-cam)").forEach((box) => {
    const host = lastLine(box.previousElementSibling);
    if (!host) return;
    const summary = box.querySelector(":scope > summary");
    const label = (summary?.textContent || "Grounding screenshot").trim();
    summary?.setAttribute("title", label);
    summary?.setAttribute("aria-label", label);
    box.classList.add("grounding-cam");
    host.append(" ", box);
  });
}

/**
 * Turns each `.evd-switch` (see lib/markdown.ts's evidenceSwitch and
 * questionSwitches) into a tablist, one panel at a time, first panel first:
 * Revised Quote | Original Quote | Original Screenshot on Evidence pages,
 * Question | Original Quote | Original Screenshot on Question pages.
 * Left/Right (and Home/End) move between tabs, as in the WAI-ARIA tabs pattern.
 */
function setupEvidenceSwitches(root: HTMLElement) {
  root.querySelectorAll<HTMLElement>(".evd-switch:not(.is-ready)").forEach((sw, n) => {
    const panels = Array.from(sw.querySelectorAll<HTMLElement>(":scope > .evd-panel"));
    if (panels.length < 2) {
      sw.classList.add("is-ready");
      return;
    }
    const list = document.createElement("div");
    list.className = "evd-tabs";
    list.setAttribute("role", "tablist");
    // e.g. "Show the revised quote, the original quote or the original screenshot"
    const names = panels.map((p, i) => (p.dataset.evdTab || `Panel ${i + 1}`).toLowerCase());
    list.setAttribute("aria-label", `Show the ${names.slice(0, -1).join(", the ")} or the ${names[names.length - 1]}`);
    const tabs = panels.map((panel, i) => {
      const name = panel.dataset.evdTab || `Panel ${i + 1}`;
      const tab = document.createElement("button");
      tab.type = "button";
      tab.className = "evd-tab";
      tab.textContent = name;
      tab.id = `evd-tab-${n}-${i}`;
      panel.id = `evd-panel-${n}-${i}`;
      tab.setAttribute("role", "tab");
      tab.setAttribute("aria-controls", panel.id);
      panel.setAttribute("role", "tabpanel");
      panel.setAttribute("aria-labelledby", tab.id);
      panel.tabIndex = 0;
      list.append(tab);
      return tab;
    });
    const select = (i: number, focus: boolean) => {
      tabs.forEach((t, j) => {
        t.setAttribute("aria-selected", String(i === j));
        t.tabIndex = i === j ? 0 : -1;
        panels[j].hidden = i !== j;
      });
      if (focus) tabs[i].focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener("click", () => select(i, false));
      t.addEventListener("keydown", (e) => {
        const last = tabs.length - 1;
        const to = e.key === "ArrowRight" ? (i === last ? 0 : i + 1) : e.key === "ArrowLeft" ? (i === 0 ? last : i - 1) : e.key === "Home" ? 0 : e.key === "End" ? last : -1;
        if (to < 0) return;
        e.preventDefault();
        select(to, true);
      });
    });
    sw.prepend(list);
    select(0, false);
    sw.classList.add("is-ready");
  });
}

/**
 * Renders a node's pre-built HTML body and boots mermaid for any
 * `.mermaid` blocks inside it (see lib/markdown.ts's activateMermaid) —
 * mermaid only runs client-side, so this can't happen in the server
 * component that renders the rest of the page.
 */
export default function NodeArticle({ html }: { html: string }) {
  const ref = useRef<HTMLElement>(null);

  // Toolbars (full screen, copy, download, grounding screenshot) on tables and figures, and tooltips on node links.
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    setupEvidenceSwitches(el);
    attachGroundingCameras(el);
    return enhanceMedia(el);
  }, [html]);

  // Most sections start closed, so a link to a section (#methods) or to a row
  // inside one (#qa-data-leakage) opens every closed section around it.
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const openTarget = () => {
      const id = decodeURIComponent(window.location.hash.slice(1));
      const target = id ? document.getElementById(id) : null;
      if (!target || !el.contains(target)) return;
      let changed = false;
      // A target inside a hidden Quote or Screenshot panel switches to that tab.
      const panel = target.closest<HTMLElement>(".evd-panel[hidden]");
      if (panel) {
        document.querySelector<HTMLButtonElement>(`[role="tab"][aria-controls="${panel.id}"]`)?.click();
        changed = true;
      }
      const summary = target.closest("summary");
      const own = summary?.parentElement;
      if (own instanceof HTMLDetailsElement && !own.open) {
        own.open = true;
        changed = true;
      }
      for (let d = target.parentElement?.closest("details"); d; d = d.parentElement?.closest("details")) {
        if (!d.open) {
          d.open = true;
          changed = true;
        }
      }
      if (changed) target.scrollIntoView();
    };
    openTarget();
    window.addEventListener("hashchange", openTarget);
    return () => window.removeEventListener("hashchange", openTarget);
  }, [html]);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const blocks = Array.from(el.querySelectorAll<HTMLDivElement>(".mermaid"));
    if (blocks.length === 0) return;

    // Snapshot each diagram's source text synchronously, right now — before
    // the async `import("mermaid")` gap. Some browser extensions (glossary/
    // dictionary term highlighters, translators) rewrite page text
    // asynchronously and can inject markup (e.g. <a class="glossary-...">)
    // into this div in that window. mermaid.run() re-scans the live DOM node
    // when it finally runs, so it can end up parsing corrupted text through
    // no fault of the diagram source itself. Capturing the string now and
    // rendering from that string instead avoids the race entirely.
    const sources = blocks.map((b) => b.textContent || "");

    let cancelled = false;
    import("mermaid").then(async ({ default: mermaid }) => {
      if (cancelled) return;
      mermaid.initialize({ startOnLoad: false, theme: "neutral", securityLevel: "strict" });
      for (let i = 0; i < blocks.length; i++) {
        try {
          const { svg } = await mermaid.render(`mermaid-svg-${i}-${Date.now()}`, sources[i]);
          if (!cancelled) {
            blocks[i].innerHTML = svg;
            // mermaid's "neutral" theme sets an inline background-color on
            // its own root <svg> (light gray, meant for a white page) — strip
            // it so the diagram shows the site's own themed background
            // instead of a light rectangle sitting on top of it.
            blocks[i].querySelector("svg")?.style.removeProperty("background-color");
            wrapWithToolbar(blocks[i]);
          }
        } catch (err) {
          console.error("Mermaid diagram failed to render:", err);
        }
      }
    });
    return () => {
      cancelled = true;
    };
  }, [html]);

  return (
    <article
      ref={ref}
      className="prose-node min-w-0 flex-1"
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
}
