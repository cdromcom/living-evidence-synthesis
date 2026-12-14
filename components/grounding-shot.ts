/**
 * Grounding screenshots open in the right sidebar (JP, 2026-12-13), not inline
 * under the line. The camera button sends this event; NodeLayout shows the
 * screenshot, its caption, citation and location in its side panel.
 */
export const OPEN_SHOT_EVENT = "lives:open-shot";

export type ShotDetail = { label: string; html: string; trigger: HTMLElement | null };

export function openShot(detail: ShotDetail) {
  window.dispatchEvent(new CustomEvent<ShotDetail>(OPEN_SHOT_EVENT, { detail }));
}
