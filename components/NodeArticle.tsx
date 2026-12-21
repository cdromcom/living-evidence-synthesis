"use client";

import { useEffect, useRef } from "react";
import { enhanceMedia } from "./media-tools";
import { openShot } from "./grounding-shot";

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
 * article column, so the default is a horizontal scroll; this scales it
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
  // The plotting area itself also opens/closes full screen on click. A
  // diagram big enough to want full screen for is reason enough to make the
  // whole thing the click target, not just the small toolbar button.
  block.addEventListener("click", toggleFullscreen);
  figure.addEventListener("fullscreenchange", () => {
    const active = document.fullscreenElement === figure;
    fullscreenBtn.innerHTML = `${iconSvg(active ? COLLAPSE_ICON : EXPAND_ICON)}<span>${
      active ? "Exit full screen" : "Full screen"
    }</span>`;
    figure.classList.toggle("is-fullscreen", active);
    // Entering full screen defaults to Fit to view: the diagram's native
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
  if (el.tagName === "P") return el;
  // A loose list item wraps its text in <p>; the camera goes inside that <p> so it stays on the line.
  if (el.tagName === "LI") return el.lastElementChild?.tagName === "P" ? el.lastElementChild : el;
  if (el.tagName === "UL" || el.tagName === "OL") return lastLine(el.lastElementChild);
  if (el.tagName === "BLOCKQUOTE") return lastLine(el.lastElementChild);
  if (el.classList.contains("callout")) return lastLine(el.querySelector(":scope > .callout-body")?.lastElementChild ?? null);
  return null;
}

const CAMERA_SVG =
  '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg>';

/**
 * Each grounding screenshot box becomes a small round camera button (JP,
 * 2026-12-13): at the end of the node line it follows (a list item, a
 * paragraph, or the last line of a quote box), or, when it follows a table or
 * anything else, right after its section's heading. Clicking the camera opens
 * the screenshot and its details in the right sidebar. The box itself stays in
 * the page, hidden, so print and the table toolbar can still use it.
 */
function attachGroundingCameras(root: HTMLElement) {
  root.querySelectorAll<HTMLDetailsElement>("details.callout-grounding:not(.grounding-src)").forEach((box) => {
    const summary = box.querySelector(":scope > summary");
    // The page number label ("quote, p. 14") is not shown anywhere (JP, 2026-12-14).
    const label = "Original Screenshot";
    void summary;
    const html = box.querySelector(":scope > .callout-body")?.innerHTML ?? "";
    box.classList.add("grounding-src");
    const cam = document.createElement("button");
    cam.type = "button";
    cam.className = "grounding-cam-btn";
    cam.title = label;
    cam.setAttribute("aria-label", label);
    cam.innerHTML = CAMERA_SVG;
    cam.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      openShot({ label, html, trigger: cam });
    });
    box.dataset.shot = "1";
    box.addEventListener("lives:show", () => openShot({ label, html, trigger: cam }));
    const host = lastLine(box.previousElementSibling);
    if (host) {
      host.append(" ", cam);
      return;
    }
    const heading = box.closest("details.accordion-section")?.querySelector(":scope > summary > :is(h2, h3, h4)");
    if (heading) heading.append(" ", cam);
    else box.before(cam);
  });
}

/**
 * On Source pages the "N prompts reported" disclosure goes into the Methods
 * Tools table as a row with Type "Prompts" (JP, 2026-12-13), not under the
 * title. With no Tools table it goes at the end of Methods, under a "Prompts"
 * label.
 */
function movePromptsIntoTools(root: HTMLElement) {
  const holder = document.getElementById("src-prompts");
  const block = holder?.firstElementChild;
  if (!holder || !block) return;
  const label = Array.from(root.querySelectorAll("p, .field-label, h3, h4")).find((el) => /^Tools\.?:?$/.test((el.textContent || "").trim()));
  let next = label?.nextElementSibling ?? null;
  while (next && next.tagName !== "TABLE" && !next.querySelector("table") && next.tagName !== "P") next = next.nextElementSibling;
  const table = next?.tagName === "TABLE" ? next : next?.querySelector("table");
  const body = table?.querySelector("tbody");
  if (body) {
    const tr = document.createElement("tr");
    const type = document.createElement("td");
    type.textContent = "Prompts";
    const cell = document.createElement("td");
    cell.append(block);
    tr.append(type, cell);
    body.append(tr);
  } else {
    const methods = Array.from(root.querySelectorAll("details.accordion-section")).find((d) =>
      /Methods/.test(d.querySelector(":scope > summary")?.textContent || "")
    );
    const target = methods?.querySelector(":scope > .accordion-body");
    if (!target) {
      holder.hidden = false;
      return;
    }
    const p = document.createElement("p");
    const strong = document.createElement("strong");
    strong.textContent = "Prompts";
    p.append(strong);
    target.append(p, block);
  }
  holder.remove();
}

/**
 * On Source pages some Evidence list items are findings with no evidence page
 * of their own (plain bold text, no link). They move into one closed
 * "More findings" list at the end of the section (JP, 2026-12-13).
 */
function tuckUnlinkedFindings(root: HTMLElement) {
  root.querySelectorAll<HTMLUListElement>(".accordion-body > ul").forEach((ul) => {
    const items = Array.from(ul.children).filter((li) => li.tagName === "LI");
    const linked = items.filter((li) => li.querySelector(':scope > a[href^="/nodes/EVD-"], :scope > p > a[href^="/nodes/EVD-"]'));
    const plain = items.filter((li) => !li.querySelector('a[href^="/nodes/"]'));
    if (linked.length === 0 || plain.length === 0 || ul.dataset.tucked) return;
    ul.dataset.tucked = "1";
    const more = document.createElement("details");
    more.className = "unlinked-findings";
    const sum = document.createElement("summary");
    sum.textContent = `${plain.length} more ${plain.length === 1 ? "finding" : "findings"} without an evidence page`;
    const list = document.createElement("ul");
    plain.forEach((li) => list.append(li));
    more.append(sum, list);
    ul.after(more);
  });
}

/**
 * Layout experiments for Source pages (JP, 2026-12-13): `?layout=a|b|c` sets
 * data-layout on the article and marks Methods and every top-level section
 * after it (.lay-sec, data-sec = its heading id), so globals.css can lay out
 * that part of the page three ways. No parameter: one column (JP, 2026-12-21).
 */
function markLayout(root: HTMLElement) {
  delete root.dataset.layout;
  // One column is the default everywhere (JP, 2026-12-21: no multi-column sections from Methods down);
  // ?layout=a|b|c still show the old experiments for comparison.
  const layout = new URLSearchParams(window.location.search).get("layout") ?? "none";
  if (!["a", "b", "c"].includes(layout)) return;
  const sections = Array.from(root.querySelectorAll<HTMLDetailsElement>(":scope > details.accordion-section"));
  const start = sections.findIndex((d) => d.querySelector(":scope > summary > h2#methods"));
  if (start < 0) return;
  root.dataset.layout = layout;
  sections.slice(start).forEach((d) => {
    d.classList.add("lay-sec");
    d.dataset.sec = d.querySelector(":scope > summary > h2")?.id ?? "";
  });
}

/**
 * Turns each `.evd-switch` (see lib/markdown.ts's evidenceSwitch and
 * questionSwitches) into a tablist, one panel at a time, first panel first:
 * Paraphrased Quote | Original Quote | Original Screenshot under "Provenance" on every node page,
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
 * `.mermaid` blocks inside it (see lib/markdown.ts's activateMermaid);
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
    tuckUnlinkedFindings(el);
    movePromptsIntoTools(el);
    attachGroundingCameras(el);
    markLayout(el);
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

    // Snapshot each diagram's source text synchronously, right now, before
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
            // its own root <svg> (light gray, meant for a white page); strip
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
