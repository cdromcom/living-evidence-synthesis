"use client";

import { useEffect, useRef, useState } from "react";

const CANVAS_URL = "https://dg-tldraw-web-view.vercel.app/c/sips2027";
const CANVAS_ORIGIN = new URL(CANVAS_URL).origin;

type Theme = "light" | "dark";

/** The site's theme: data-theme on <html> when the reader picked one, otherwise the system setting. */
function currentTheme(): Theme {
  const set = document.documentElement.getAttribute("data-theme");
  if (set === "dark" || set === "light") return set;
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

/**
 * The Synthesis board follows the site's light or dark theme (JP, 2026-12-20). The canvas is a
 * separate app in an iframe, so the theme goes to it two ways: `?theme=` on first load, and a
 * `{ type: "lives:theme", theme }` message whenever the reader switches theme, so the board is not
 * reloaded. The canvas app has to read both (dg-tldraw-web-view, web/components/Canvas.tsx); a
 * canvas build that does not read them yet stays light, as before.
 */
export default function SynthesisCanvas() {
  const frame = useRef<HTMLIFrameElement>(null);
  const [initial, setInitial] = useState<Theme | null>(null);

  useEffect(() => {
    setInitial(currentTheme());
    const send = () => frame.current?.contentWindow?.postMessage({ type: "lives:theme", theme: currentTheme() }, CANVAS_ORIGIN);
    const obs = new MutationObserver(send);
    obs.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    mq.addEventListener("change", send);
    return () => {
      obs.disconnect();
      mq.removeEventListener("change", send);
    };
  }, []);

  return (
    <div className="synthesis-board bg-paper" style={{ height: "calc(100dvh - 3.5rem)" }}>
      {initial && (
        <iframe
          ref={frame}
          src={`${CANVAS_URL}?theme=${initial}`}
          title="Synthesis canvas"
          allow="fullscreen; clipboard-read; clipboard-write"
          className="block h-full w-full border-0 bg-paper"
          onLoad={() => frame.current?.contentWindow?.postMessage({ type: "lives:theme", theme: currentTheme() }, CANVAS_ORIGIN)}
        />
      )}
    </div>
  );
}
