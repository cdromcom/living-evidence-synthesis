"use client";

import { useEffect, useSyncExternalStore } from "react";
import { shouldIgnoreShortcut } from "./Kbd";

type Theme = "light" | "dark";

// A tiny external store rather than useState+useEffect: the initial value
// can only be read in the browser (localStorage/matchMedia), which
// useSyncExternalStore handles without the render-then-immediately-correct
// flash a mount effect would need, and without ever calling setState from
// inside an effect. Module-level since there's one theme per tab; no
// listener is needed for changes originating outside this module (matching
// the previous effect, which never re-read matchMedia after mount either).
let currentTheme: Theme | null = null;
let listeners: Array<() => void> = [];

function readStoredTheme(): Theme {
  const stored = window.localStorage.getItem("theme") as Theme | null;
  return (
    stored ??
    (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")
  );
}

function getSnapshot(): Theme {
  if (currentTheme === null) currentTheme = readStoredTheme();
  return currentTheme;
}

function getServerSnapshot(): Theme | null {
  return null;
}

function subscribe(callback: () => void) {
  listeners.push(callback);
  return () => {
    listeners = listeners.filter((l) => l !== callback);
  };
}

function applyTheme(next: Theme) {
  currentTheme = next;
  document.documentElement.setAttribute("data-theme", next);
  window.localStorage.setItem("theme", next);
  for (const listener of listeners) listener();
}

// Every switch cross-fades the old page into the new one (JP, 2026-12-20),
// through the View Transitions API where the browser has it; without it, or
// with reduced motion asked for, the theme changes at once.
function setTheme(next: Theme) {
  if (next === currentTheme) return;
  const doc = document as Document & { startViewTransition?: (cb: () => void) => unknown };
  if (doc.startViewTransition && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    doc.startViewTransition(() => applyTheme(next));
  } else applyTheme(next);
}

export default function ThemeToggle() {
  const theme = useSyncExternalStore(subscribe, getSnapshot, getServerSnapshot);

  // L for light mode, D for dark mode, on every page; no key-cap hints (JP, 2026-12-20).
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (shouldIgnoreShortcut(e) || e.shiftKey) return;
      const key = e.key.toLowerCase();
      if (key !== "l" && key !== "d") return;
      e.preventDefault();
      setTheme(key === "l" ? "light" : "dark");
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  function toggle() {
    setTheme(theme === "dark" ? "light" : "dark");
  }

  return (
    <button
      type="button"
      onClick={toggle}
      aria-label={
        theme === null
          ? "Toggle theme"
          : theme === "dark"
            ? "Switch to light mode"
            : "Switch to dark mode"
      }
      // A 44 px click area (Dannaway p. 273) around the same 32 px circle and icon.
      className="group flex h-11 w-11 shrink-0 items-center justify-center rounded-full text-ink"
    >
      <span className="flex h-8 w-8 items-center justify-center rounded-full border border-border bg-card transition-colors group-hover:border-forest group-hover:text-forest">
      {theme === "dark" ? (
        // sun icon (click to go light)
        <svg
          width="15"
          height="15"
          viewBox="0 0 24 24"
          aria-hidden="true"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" />
        </svg>
      ) : (
        // moon icon (click to go dark; also default render before hydration)
        <svg
          width="15"
          height="15"
          viewBox="0 0 24 24"
          aria-hidden="true"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79Z" />
        </svg>
      )}
      </span>
    </button>
  );
}
