"use client";

import { useEffect, useId, useLayoutEffect, useRef, useState, type ReactNode } from "react";
import { TONE_BG, type Scale } from "@/lib/scales";

// These chips server-render, and React warns that useLayoutEffect does nothing
// on the server. The edge-flip below still wants to run before paint in the
// browser so the card never appears left and then jumps right.
const useIsomorphicLayoutEffect = typeof window === "undefined" ? useEffect : useLayoutEffect;

// A step's `value` and `label` sometimes collapse to the same word (e.g. a
// disclosure level literally named "Disclosed" whose label dict also just
// says "Disclosed"), showing that word twice in a row reads as a stutter,
// so the second copy is dropped rather than chasing every label dict by hand.
const sameText = (a: string, b: string) => a.trim().toLowerCase() === b.trim().toLowerCase();

/**
 * Wraps a signal chip and, on hover or keyboard focus, shows the whole scale
 * the chip is drawn from (every level, its color, and what that level means),
 * with the chip's own value marked.
 *
 * A native `title` can't render a color swatch, and the color *is* half the
 * encoding, so the description that used to live in `title` moves in here.
 * It stays reachable without hover through the visually-hidden copy below.
 */
export default function ScaleTooltip({
  scale,
  current,
  description,
  currentLabel = "this paper",
  hideSteps = false,
  children,
}: {
  scale: Scale;
  /** The chip's own value, matched against each step's `key`. */
  current: string;
  /** Sentence describing this chip's current value, shown above the scale. */
  description: string;
  /** Marks the current step, e.g. "this paper" or "this claim". */
  currentLabel?: string;
  /** Show only the description, without the list of levels (the Weighted Evidence card, JP 2026-12-14). */
  hideSteps?: boolean;
  children: ReactNode;
}) {
  const id = useId();
  // One width for the value column, so every label starts at the same place.
  const valueWidth = `${Math.max(...scale.steps.map((s) => s.value.length))}ch`;
  const [open, setOpen] = useState(false);
  const [alignRight, setAlignRight] = useState(false);
  const wrapRef = useRef<HTMLSpanElement>(null);
  const popRef = useRef<HTMLSpanElement>(null);
  const triggerRef = useRef<HTMLSpanElement>(null);
  // A chip without its own link or button (a plain label) gets a tab stop, so
  // the scale can be opened by keyboard focus or by a tap on a touch screen.
  const [needsTabStop, setNeedsTabStop] = useState(false);
  useEffect(() => {
    const focusable = triggerRef.current?.querySelector(
      'a[href], button, input, select, textarea, [tabindex]:not([tabindex="-1"])'
    );
    // Reading the DOM after mount is the only way to know; it cannot be derived during render.
    setNeedsTabStop(!focusable);
  }, [children]);

  // Flip the popover to the chip's right edge when opening it on the left
  // would push it past the viewport: chips sit in wrapped rows, so the last
  // chip in a row is routinely close enough to matter.
  useIsomorphicLayoutEffect(() => {
    if (!open || !popRef.current) return;
    const rect = popRef.current.getBoundingClientRect();
    setAlignRight(rect.right > window.innerWidth - 8);
  }, [open]);

  useEffect(() => {
    if (!open) return;
    function onKey(e: KeyboardEvent) {
      if (e.key === "Escape") setOpen(false);
    }
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, [open]);

  return (
    <span
      ref={wrapRef}
      className="relative inline-flex"
      onMouseEnter={() => setOpen(true)}
      onMouseLeave={() => setOpen(false)}
      onFocusCapture={() => setOpen(true)}
      onBlurCapture={(e) => {
        if (!wrapRef.current?.contains(e.relatedTarget as Node)) setOpen(false);
      }}
    >
      <span
        ref={triggerRef}
        aria-describedby={id}
        tabIndex={needsTabStop ? 0 : undefined}
        className="inline-flex rounded-sm focus-visible:outline focus-visible:outline-2 focus-visible:outline-forest"
      >
        {children}
      </span>

      {/* Available to screen readers and to anyone who can't hover. */}
      <span className="sr-only">
        {description}
        {!hideSteps && (
          <>
            {" "}Scale:{" "}
            {scale.steps.map((s) => (sameText(s.value, s.label) ? s.value : `${s.value}: ${s.label}`)).join("; ")}.
          </>
        )}
      </span>

      {open && (
        <span
          id={id}
          ref={popRef}
          role="tooltip"
          className={`absolute top-full z-30 mt-1.5 ${hideSteps ? "w-72" : "w-[23rem]"} max-w-[calc(100vw-2rem)] rounded-lg border border-border bg-card p-3 text-left shadow-lg ${
            alignRight ? "right-0" : "left-0"
          }`}
        >
          <span className="block text-xs leading-snug text-ink/80">{description}</span>

          {!hideSteps && (
          <span className="mt-2.5 block border-t border-border pt-2.5">
            {scale.what && (
              <span className="mb-1.5 block text-xs leading-snug text-muted-ink">{scale.what}</span>
            )}
            <span className="block space-y-1">
              {scale.steps.map((step) => {
                const isCurrent = step.key === current;
                return (
                  <span
                    key={step.key}
                    className={`flex items-baseline gap-2 rounded px-1 py-0.5 text-xs leading-snug ${
                      isCurrent ? "bg-accent-wash text-ink" : "text-muted-ink"
                    }`}
                  >
                    <span
                      className={`mt-[0.3rem] h-2 w-2 shrink-0 rounded-full ${TONE_BG[step.tone]}`}
                      aria-hidden
                    />
                    <span
                      className={`shrink-0 tabular-nums ${isCurrent ? "font-semibold" : "font-medium"}`}
                      style={{ minWidth: valueWidth }}
                    >
                      {step.value}
                    </span>
                    {!sameText(step.value, step.label) && (
                      <span className="text-muted-ink">{step.label}</span>
                    )}
                    {isCurrent && <span className="ml-auto shrink-0 text-xs text-forest">{currentLabel}</span>}
                  </span>
                );
              })}
            </span>
          </span>

          )}

          {!hideSteps && scale.note && (
            <span className="mt-2 block border-t border-border pt-2 text-xs leading-snug text-muted-ink">
              {scale.note}
            </span>
          )}
        </span>
      )}
    </span>
  );
}
