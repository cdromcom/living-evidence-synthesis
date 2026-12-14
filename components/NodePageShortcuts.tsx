"use client";

import { useEffect } from "react";
import { NODE_TYPE_ORDER } from "@/lib/data-shared";
import { shouldIgnoreShortcut } from "./Kbd";

/**
 * Node page keys, shown as key caps on the controls they press and listed in
 * the "?" panel: 1 to 5 open or close a Linked nodes group (same numbers as the
 * graph filters), Q shows or hides Quality Signals, C shows or hides the citation, R opens or closes Review this node.
 */
export default function NodePageShortcuts() {
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (shouldIgnoreShortcut(e) || e.shiftKey) return;
      const key = e.key.toLowerCase();
      const n = Number(key);
      if (n >= 1 && n <= NODE_TYPE_ORDER.length) {
        const group = document.querySelector<HTMLDetailsElement>(`details[data-linked-type="${NODE_TYPE_ORDER[n - 1]}"]`);
        if (!group) return;
        e.preventDefault();
        group.open = !group.open;
        group.querySelector<HTMLElement>("summary")?.focus();
        return;
      }
      const button = document.querySelector<HTMLElement>(`[data-page-key="${key}"]`);
      if (button) {
        e.preventDefault();
        button.click();   // no focus() after: it left a focus ring on the control (JP, 2026-12-14)
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);
  return null;
}
