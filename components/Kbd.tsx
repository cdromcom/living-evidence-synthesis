"use client";

import { useSyncExternalStore } from "react";

/** Same look as the ⌘K hint on the Search button (14 px mono, bordered). */
export const KBD_CLASS = "mono rounded border border-border bg-muted-surface px-1.5 py-0.5 text-xs font-normal text-muted-ink";

export default function Kbd({
  children,
  className,
  "aria-hidden": ariaHidden,
}: {
  children: React.ReactNode;
  className?: string;
  "aria-hidden"?: boolean;
}) {
  return (
    <kbd className={`${KBD_CLASS} ${className ?? ""}`} aria-hidden={ariaHidden}>
      {children}
    </kbd>
  );
}

function isMac() {
  return /Mac|iPhone|iPad|iPod/.test(navigator.platform || navigator.userAgent);
}
const noSubscribe = () => () => {};

/** "⌘" on Apple devices, "Ctrl" elsewhere. The server renders "⌘". */
export function useModKey(): string {
  return useSyncExternalStore(noSubscribe, () => (isMac() ? "⌘" : "Ctrl"), () => "⌘");
}

/**
 * True when a key press should be left alone: typing in a field, a modifier
 * held (so browser shortcuts such as ⌘R still work), or a modal dialog open
 * that the shortcut does not belong to.
 */
export function shouldIgnoreShortcut(e: KeyboardEvent, allowInDialog = false): boolean {
  if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey || e.isComposing) return true;
  const t = e.target as HTMLElement | null;
  if (t && (t.isContentEditable || /^(TEXTAREA|SELECT)$/.test(t.tagName))) return true;
  // Checkboxes and buttons only use Space and Enter, so letter keys can still act.
  if (t instanceof HTMLInputElement && !/^(checkbox|radio|button|submit|reset)$/.test(t.type)) return true;
  if (!allowInDialog && document.querySelector('[role="dialog"][aria-modal="true"]')) return true;
  return false;
}
