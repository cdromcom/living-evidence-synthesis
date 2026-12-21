/**
 * Tables and figures on a node page (JP, 2026-11-28): every table and every grounding screenshot gets a small toolbar,
 * and clicking the table or figure itself opens a near full-screen view that closes when clicked again or on Escape.
 *   Copy          as Markdown (tables), PNG or JPG (a browser that cannot copy a JPG to the clipboard gets a PNG and a note)
 *   Download      as .md (tables), .png or .jpg
 *   Full screen   enlarge the table or figure (click it again, or press Escape, to leave)
 *   The three are icons only, in that order (JP, 2026-12-20).
 *   Grounding     (camera icon) opens the grounding screenshot of the table or figure with its caption and citation, in the page and in full screen
 * Node links show no tooltip. No dependency: the PNG and JPG are drawn from the table through an SVG foreignObject
 * (styles inlined) or straight from the image, both same-origin.
 */

const SVG_OPEN =
  '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">';
const CAMERA = SVG_OPEN + '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg>';
const COPY = SVG_OPEN + '<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
const DOWNLOAD = SVG_OPEN + '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="M7 10l5 5 5-5"/><path d="M12 15V3"/></svg>';
const EXPAND =
  '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
  '<path d="M8 3H5a2 2 0 0 0-2 2v3M16 3h3a2 2 0 0 1 2 2v3M8 21H5a2 2 0 0 1-2-2v-3M16 21h3a2 2 0 0 0 2-2v-3"/></svg>';

type Fmt = "md" | "png" | "jpg";

function slug(s: string): string {
  return (s || "figure").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60) || "figure";
}

/** Table to GitHub-flavoured Markdown, first row as the header. */
export function tableToMarkdown(table: HTMLTableElement): string {
  const rows = Array.from(table.querySelectorAll("tr")).map((tr) =>
    Array.from(tr.children).map((c) => (c.textContent || "").replace(/\s+/g, " ").replace(/\|/g, "\\|").trim())
  );
  if (!rows.length) return "";
  const width = Math.max(...rows.map((r) => r.length));
  const pad = (r: string[]) => [...r, ...Array(width - r.length).fill("")];
  const line = (r: string[]) => `| ${pad(r).join(" | ")} |`;
  return [line(rows[0]), `| ${Array(width).fill("---").join(" | ")} |`, ...rows.slice(1).map(line)].join("\n") + "\n";
}

function inlineStyles(src: Element, dst: Element) {
  const cs = getComputedStyle(src);
  let css = "";
  for (let i = 0; i < cs.length; i++) css += `${cs[i]}:${cs.getPropertyValue(cs[i])};`;
  dst.setAttribute("style", css);
  for (let i = 0; i < src.children.length; i++) inlineStyles(src.children[i], dst.children[i]);
}

async function tableToCanvas(table: HTMLElement, scale = 2): Promise<HTMLCanvasElement> {
  const clone = table.cloneNode(true) as HTMLElement;
  inlineStyles(table, clone);
  const rect = table.getBoundingClientRect();
  const w = Math.ceil(rect.width) + 2;
  const h = Math.ceil(rect.height) + 2;
  const xml = new XMLSerializer().serializeToString(clone);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><foreignObject x="1" y="1" width="${w - 2}" height="${h - 2}">${xml}</foreignObject></svg>`;
  const img = new Image();
  img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  await img.decode();
  const canvas = document.createElement("canvas");
  canvas.width = w * scale;
  canvas.height = h * scale;
  const ctx = canvas.getContext("2d")!;
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.scale(scale, scale);
  ctx.drawImage(img, 0, 0);
  return canvas;
}

async function imageToCanvas(image: HTMLImageElement): Promise<HTMLCanvasElement> {
  if (!image.complete) await image.decode();
  const canvas = document.createElement("canvas");
  canvas.width = image.naturalWidth;
  canvas.height = image.naturalHeight;
  const ctx = canvas.getContext("2d")!;
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(image, 0, 0);
  return canvas;
}

function toBlob(canvas: HTMLCanvasElement, type: string): Promise<Blob> {
  return new Promise((res, rej) => canvas.toBlob((b) => (b ? res(b) : rej(new Error("no image"))), type, 0.95));
}

function say(host: HTMLElement, text: string) {
  let n = host.querySelector<HTMLElement>(".media-note");
  if (!n) {
    n = document.createElement("span");
    n.className = "media-note";
    n.setAttribute("role", "status");
    host.append(n);
  }
  n.textContent = text;
  window.setTimeout(() => {
    if (n && n.textContent === text) n.textContent = "";
  }, 2600);
}

interface Subject {
  /** The element that is exported and enlarged (a table or an image). */
  el: HTMLElement;
  kind: "table" | "image";
  name: string;
  /** The grounding callout of this table or figure, if any. */
  grounding: HTMLElement | null;
}

async function exportAs(s: Subject, fmt: Fmt, mode: "copy" | "download", host: HTMLElement) {
  try {
    if (fmt === "md") {
      if (s.kind !== "table") return say(host, "Markdown is for tables only");
      const md = tableToMarkdown(s.el as HTMLTableElement);
      if (mode === "copy") {
        await navigator.clipboard.writeText(md);
        return say(host, "Copied as Markdown");
      }
      return save(new Blob([md], { type: "text/markdown" }), `${s.name}.md`);
    }
    const canvas = s.kind === "table" ? await tableToCanvas(s.el) : await imageToCanvas(s.el as HTMLImageElement);
    const type = fmt === "png" ? "image/png" : "image/jpeg";
    const blob = await toBlob(canvas, type);
    if (mode === "download") return save(blob, `${s.name}.${fmt}`);
    try {
      await navigator.clipboard.write([new ClipboardItem({ [type]: blob })]);
      say(host, `Copied as ${fmt.toUpperCase()}`);
    } catch {
      await navigator.clipboard.write([new ClipboardItem({ "image/png": await toBlob(canvas, "image/png") })]);
      say(host, "Copied as PNG (this browser cannot copy a JPG)");
    }
  } catch (e) {
    console.error(e);
    say(host, "That did not work in this browser");
  }
}

function save(blob: Blob, filename: string) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  document.body.append(a);
  a.click();
  a.remove();
  window.setTimeout(() => URL.revokeObjectURL(a.href), 4000);
}

function button(label: string, html: string, onClick: (e: MouseEvent) => void): HTMLButtonElement {
  const b = document.createElement("button");
  b.type = "button";
  b.className = "media-btn";
  b.setAttribute("aria-label", label);
  b.title = label;
  b.innerHTML = html;
  b.addEventListener("click", (e) => {
    e.stopPropagation();
    onClick(e);
  });
  return b;
}

function menu(label: string, mode: "copy" | "download", s: Subject, host: HTMLElement): HTMLElement {
  const d = document.createElement("details");
  d.className = "media-menu";
  const sum = document.createElement("summary");
  sum.className = "media-btn";
  sum.innerHTML = mode === "copy" ? COPY : DOWNLOAD;
  sum.setAttribute("aria-label", label);
  sum.title = label;
  sum.addEventListener("click", (e) => e.stopPropagation());
  const list = document.createElement("div");
  list.className = "media-menu-list";
  const fmts: Fmt[] = s.kind === "table" ? ["md", "png", "jpg"] : ["png", "jpg"];
  for (const f of fmts) {
    list.append(
      button(`${label} as .${f}`, `.${f}`, () => {
        d.open = false;
        void exportAs(s, f, mode, host);
      })
    );
  }
  d.append(sum, list);
  // One format menu open at a time, page-wide (JP, 2026-12-21): opening one closes any other.
  d.addEventListener("toggle", () => {
    if (!d.open) return;
    document.querySelectorAll<HTMLDetailsElement>("details.media-menu[open]").forEach((o) => {
      if (o !== d) o.open = false;
    });
  });
  return d;
}

/** The grounding callout (a <details>) that follows a table or figure within the next two siblings. */
function groundingAfter(node: Element): HTMLElement | null {
  let n = node.nextElementSibling;
  for (let i = 0; i < 2 && n; i++, n = n.nextElementSibling) {
    if (n.classList.contains("callout-grounding")) return n as HTMLElement;
  }
  return null;
}

function toolbar(s: Subject, host: HTMLElement, opts: { overlay?: boolean; onGround?: () => void; onClose?: () => void }): HTMLElement {
  const bar = document.createElement("div");
  bar.className = "media-toolbar";
  // Copy, Download, Full screen, icons only (JP, 2026-12-20); each keeps its name for screen readers and as a tooltip.
  bar.append(menu("Copy", "copy", s, host), menu("Download", "download", s, host));
  if (!opts.overlay) bar.append(button("Full screen", EXPAND, () => openOverlay(s)));
  if (s.grounding) {
    bar.append(
      button("Grounding screenshot (the table or figure as printed in the paper)", `${CAMERA}<span>Grounding</span>`, () => {
        if (opts.onGround) opts.onGround();
        else if (s.grounding?.dataset.shot) s.grounding.dispatchEvent(new Event("lives:show"));
        else if (s.grounding instanceof HTMLDetailsElement) s.grounding.open = !s.grounding.open;
      })
    );
  }
  if (opts.overlay) bar.append(button("Close (Escape)", "<span>Close</span>", () => opts.onClose?.()));
  return bar;
}

let activeOverlay: HTMLElement | null = null;
// The element that had focus before the overlay opened; focus returns there on close.
let overlayReturnFocus: HTMLElement | null = null;
let overlayTrap: ((e: KeyboardEvent) => void) | null = null;

export function closeOverlay() {
  if (!activeOverlay) return;
  activeOverlay.remove();
  activeOverlay = null;
  document.body.classList.remove("media-overlay-open");
  if (overlayTrap) document.removeEventListener("keydown", overlayTrap);
  overlayTrap = null;
  const back = overlayReturnFocus;
  overlayReturnFocus = null;
  if (back && document.contains(back)) back.focus();
}

/** Keeps Tab and Shift+Tab inside the overlay. */
function trapTab(ov: HTMLElement, e: KeyboardEvent) {
  if (e.key !== "Tab") return;
  const items = Array.from(ov.querySelectorAll<HTMLElement>("button, summary, a[href]")).filter((el) => el.offsetParent !== null);
  if (items.length === 0) return;
  const first = items[0];
  const last = items[items.length - 1];
  const inside = ov.contains(document.activeElement);
  if (e.shiftKey && (document.activeElement === first || !inside)) {
    e.preventDefault();
    last.focus();
  } else if (!e.shiftKey && (document.activeElement === last || !inside)) {
    e.preventDefault();
    first.focus();
  }
}

function openOverlay(s: Subject) {
  const opener = document.activeElement instanceof HTMLElement ? document.activeElement : null;
  closeOverlay();
  overlayReturnFocus = opener;
  const ov = document.createElement("div");
  ov.className = "media-overlay";
  ov.setAttribute("role", "dialog");
  ov.setAttribute("aria-modal", "true");
  ov.setAttribute("aria-label", `${s.kind === "table" ? "Table" : "Figure"} in full screen: ${s.name.replace(/-/g, " ")}`);
  // On document, not the overlay, so Tab is caught even when focus has left the overlay.
  overlayTrap = (e) => trapTab(ov, e);
  document.addEventListener("keydown", overlayTrap);
  const stage = document.createElement("div");
  stage.className = "media-overlay-stage";
  const showTable = () => {
    stage.replaceChildren(s.el.cloneNode(true) as HTMLElement);
    showing = "main";
  };
  let showing: "main" | "grounding" = "main";
  const showGrounding = () => {
    const g = s.grounding;
    if (!g) return;
    const body = g.querySelector(".callout-body")?.cloneNode(true) as HTMLElement | undefined;
    const wrap = document.createElement("div");
    wrap.className = "media-overlay-grounding";
    if (body) wrap.append(body);
    stage.replaceChildren(wrap);
    showing = "grounding";
  };
  const ground = () => (showing === "main" ? showGrounding() : showTable());
  const bar = toolbar(s, ov, { overlay: true, onGround: ground, onClose: closeOverlay });
  stage.addEventListener("click", closeOverlay); // click the enlarged table or figure again to leave
  ov.addEventListener("click", closeOverlay);
  ov.append(bar, stage);
  document.body.append(ov);
  document.body.classList.add("media-overlay-open");
  activeOverlay = ov;
  showTable();
  // Start on Close, so Escape, Enter or Space all leave the overlay from the keyboard.
  bar.querySelector<HTMLButtonElement>('button[aria-label="Close (Escape)"]')?.focus();
}

function wrapSubject(el: HTMLElement, kind: "table" | "image", name: string) {
  const fig = document.createElement("figure");
  fig.className = `media-fig media-${kind}`;
  const s: Subject = { el, kind, name, grounding: groundingAfter(el.closest("figure.figure-embed-body") || el.closest("details.figure-embed") || el) };
  el.replaceWith(fig);
  const scroller = document.createElement("div");
  scroller.className = "media-scroll";
  scroller.append(el);
  fig.append(toolbar(s, fig, {}), scroller);
  el.addEventListener("click", (e) => {
    // Links and controls inside the table (the Prompts disclosure, camera buttons) keep their own click.
    if ((e.target as HTMLElement).closest("a, button, summary, details")) return;
    openOverlay(s);
  });
  el.classList.add("media-clickable");
}

/** A body table with more than 8 rows shows its first 8 until the reader opens the rest (JP, 2026-12-21). The control
 *  is an icon only; its name is for screen readers. Full screen, Copy and Download always use every row. The synthesis
 *  plot is not collapsed. */
const ROWS_SHOWN = 8;
const CHEVRON = `<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>`;
function collapseLongTable(t: HTMLTableElement) {
  if (t.classList.contains("plot-table") || !t.closest(".prose-node")) return;
  const n = Array.from(t.tBodies).reduce((k, b) => k + b.rows.length, 0);
  if (t.tBodies.length !== 1 || n <= ROWS_SHOWN) return;
  const fig = t.closest(".media-fig");
  if (!fig || fig.querySelector(":scope > .rows-toggle")) return;
  t.classList.add("rows-collapsed");
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "rows-toggle";
  btn.innerHTML = CHEVRON;
  const sync = () => {
    const open = !t.classList.contains("rows-collapsed");
    btn.setAttribute("aria-expanded", String(open));
    btn.setAttribute("aria-label", open ? `Show the first ${ROWS_SHOWN} rows` : `Show all ${n} rows`);
  };
  btn.addEventListener("click", () => {
    t.classList.toggle("rows-collapsed");
    sync();
  });
  sync();
  fig.append(btn);
}

/** A column whose body cells are all small numbers (counts, percentages, effect sizes) is centred, header included
 *  (JP, 2026-12-21: "center-aligned small numbers in cols if the col contains only numbers"). */
const SMALL_NUMBER = /^[−–-]?\d[\d.,]*\s?%?$/;
function centreNumberColumns(t: HTMLTableElement) {
  const body = Array.from(t.tBodies).flatMap((b) => Array.from(b.rows));
  if (!body.length) return;
  const width = Math.max(...body.map((r) => r.cells.length));
  for (let i = 0; i < width; i++) {
    const cells = body.map((r) => r.cells[i]).filter(Boolean);
    const texts = cells.map((c) => (c.textContent || "").trim()).filter((x) => x && x !== "—" && x !== "–");
    if (!texts.length || !texts.every((x) => SMALL_NUMBER.test(x) && x.length <= 8)) continue;
    for (const c of cells) { c.classList.add("num-col"); c.style.textAlign = "center"; }
    const head = t.tHead?.rows[t.tHead.rows.length - 1]?.cells[i];
    if (head) { head.classList.add("num-col"); head.style.textAlign = "center"; }
  }
}

/** Adds the toolbars and the tooltips inside one rendered article; returns the cleanup. */
export function enhanceMedia(root: HTMLElement): () => void {
  // Node links show no preview (JP, 2026-12-20), so a leftover title on one is dropped rather than turned into a tooltip.
  for (const a of Array.from(root.querySelectorAll<HTMLAnchorElement>('a[href^="/nodes/"][title]'))) a.removeAttribute("title");
  const tables = Array.from(root.querySelectorAll<HTMLTableElement>("table")).filter(
    (t) => !t.closest("details.provenance-quiet") && !t.closest(".media-fig")
  );
  for (const t of tables) {
    centreNumberColumns(t);
    const before = t.previousElementSibling?.textContent || "";
    wrapSubject(t, "table", slug(before.slice(0, 50) || "table"));
    collapseLongTable(t);
  }
  for (const img of Array.from(root.querySelectorAll<HTMLImageElement>(".callout-grounding img")).filter((i) => !i.closest(".media-fig"))) {
    const name = slug((img.getAttribute("alt") || img.getAttribute("src") || "grounding").replace(/\.[a-z]+$/i, "").slice(0, 50));
    const fig = document.createElement("figure");
    fig.className = "media-fig media-image";
    const s: Subject = { el: img, kind: "image", name, grounding: null };
    img.replaceWith(fig);
    const scroller = document.createElement("div");
    scroller.className = "media-scroll";
    scroller.append(img);
    // Screenshot buttons sit under its bottom right corner (JP, 2026-12-13).
    fig.append(scroller, toolbar(s, fig, {}));
    img.addEventListener("click", () => openOverlay(s));
    img.classList.add("media-clickable");
  }
  const onKey = (e: KeyboardEvent) => {
    if (e.key === "Escape") closeOverlay();
  };
  document.addEventListener("keydown", onKey);
  return () => {
    document.removeEventListener("keydown", onKey);
    closeOverlay();
  };
}
