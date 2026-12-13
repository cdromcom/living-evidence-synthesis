"use client";

import Kbd from "./Kbd";

/** Dispatched to open the help panel on its Shortcuts tab. */
export const OPEN_SHORTCUTS_EVENT = "lives:open-shortcuts";

type Row = { keys: string[]; label: string; click?: boolean };

export function sectionsFor(mod: string): { title: string; rows: Row[] }[] {
  return [
    {
      title: "Anywhere",
      rows: [
        { keys: [mod, "K"], label: "Search nodes" },
        { keys: ["?"], label: "Open or close Help" },
        { keys: ["Esc"], label: "Close dialog or preview" },
      ],
    },
    {
      title: "Graph",
      rows: [
        { keys: ["F"], label: "Fit to view" },
        { keys: ["Shift", "F"], label: "Full screen" },
        { keys: ["R"], label: "Reset filters" },
        { keys: ["Q"], label: "Go to Quality Signals" },
        { keys: ["E"], label: "Go to Evaluation Tasks" },
        { keys: ["S"], label: "Go to Curation status" },
        { keys: ["L"], label: "Show or hide node list" },
        { keys: ["1"], label: "Show or hide Questions" },
        { keys: ["2"], label: "Show or hide Claims" },
        { keys: ["3"], label: "Show or hide Evidence" },
        { keys: ["4"], label: "Show or hide Caveats" },
        { keys: ["5"], label: "Show or hide Sources" },
        { keys: [], click: true, label: "Open a node's page" },
        { keys: [mod], click: true, label: "Open in a new tab" },
        { keys: ["Shift"], click: true, label: "Preview it" },
      ],
    },
  ];
}

/** The shortcut list shown in the help panel's Shortcuts tab. */
export function ShortcutList({ mod }: { mod: string }) {
  return (
    <>
      {sectionsFor(mod).map((s) => (
        <section key={s.title} className="mt-3 first:mt-0">
          <h3 className="text-xs font-semibold text-muted-ink">{s.title}</h3>
          <dl className="mt-1 space-y-1">
            {s.rows.map((r) => (
              <div key={r.label} className="flex items-center justify-between gap-2 text-sm leading-snug">
                <dt className="whitespace-nowrap">{r.label}</dt>
                <dd className="flex shrink-0 items-center gap-1 whitespace-nowrap">
                  {r.keys.map((k) => (
                    <Kbd key={k} className="!py-0">{k}</Kbd>
                  ))}
                  {r.click && <span className="text-muted-ink">{r.keys.length ? "+ click" : "Click"}</span>}
                </dd>
              </div>
            ))}
          </dl>
        </section>
      ))}
    </>
  );
}
