"use client";

import { useSyncExternalStore } from "react";

// Links are quiet by default (body colour, underline on hover; JP, 2026-12-20). Readers who
// cannot rely on hover, or who want links to stand out, can turn underlines on here. The choice
// is kept in localStorage and applied before first paint by the script in app/layout.tsx.
let listeners: Array<() => void> = [];
const read = () => document.documentElement.getAttribute("data-links") === "underline";
const subscribe = (cb: () => void) => {
  listeners.push(cb);
  return () => {
    listeners = listeners.filter((l) => l !== cb);
  };
};

export default function LinkStyleToggle() {
  const on = useSyncExternalStore(subscribe, read, () => false);
  return (
    <label className="inline-flex cursor-pointer items-center gap-2 text-sm text-muted-ink hover:text-ink">
      <input
        type="checkbox"
        checked={on}
        onChange={(e) => {
          const next = e.target.checked;
          if (next) document.documentElement.setAttribute("data-links", "underline");
          else document.documentElement.removeAttribute("data-links");
          try {
            localStorage.setItem("links", next ? "underline" : "quiet");
          } catch {}
          for (const l of listeners) l();
        }}
        className="h-4 w-4 accent-forest"
      />
      Underline links
    </label>
  );
}
