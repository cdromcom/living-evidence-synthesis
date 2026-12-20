"use client";

import { useRef, useState, type KeyboardEvent } from "react";
import { Cpu, RotateCcw, UserRound, Wrench } from "lucide-react";
import { PIPELINE_STAGES, QUALITY_MODULE, type StepKind } from "@/lib/pipeline-stages";

const KIND: Record<StepKind, { label: string; Icon: typeof Cpu }> = {
  model: { label: "Model", Icon: Cpu },
  tool: { label: "Script or tool", Icon: Wrench },
  person: { label: "Person", Icon: UserRound },
};

/**
 * The six pipeline stages as a tab list: a rail of numbered stages, and the chosen stage's steps
 * below it. Arrow keys, Home and End move between stages (WAI-ARIA tabs pattern).
 */
export default function PipelineExplorer() {
  const [active, setActive] = useState(0);
  const tabs = useRef<(HTMLButtonElement | null)[]>([]);
  const stage = PIPELINE_STAGES[active];

  const move = (to: number) => {
    const i = (to + PIPELINE_STAGES.length) % PIPELINE_STAGES.length;
    setActive(i);
    tabs.current[i]?.focus();
  };
  const onKey = (e: KeyboardEvent<HTMLButtonElement>) => {
    const keys: Record<string, () => void> = {
      ArrowRight: () => move(active + 1),
      ArrowDown: () => move(active + 1),
      ArrowLeft: () => move(active - 1),
      ArrowUp: () => move(active - 1),
      Home: () => move(0),
      End: () => move(PIPELINE_STAGES.length - 1),
    };
    if (keys[e.key]) {
      e.preventDefault();
      keys[e.key]();
    }
  };

  return (
    <div className="mt-8">
      <div
        role="tablist"
        aria-label="Pipeline stages"
        className="grid grid-cols-3 gap-2 sm:grid-cols-6"
      >
        {PIPELINE_STAGES.map((s, i) => {
          const on = i === active;
          const done = i < active;
          return (
            <button
              key={s.n}
              ref={(el) => {
                tabs.current[i] = el;
              }}
              id={`stage-tab-${s.n}`}
              role="tab"
              type="button"
              aria-selected={on}
              aria-controls="stage-panel"
              tabIndex={on ? 0 : -1}
              onClick={() => setActive(i)}
              onKeyDown={onKey}
              className={`group flex flex-col items-start gap-1.5 rounded-lg border px-3 py-2.5 text-left transition-colors ${
                on ? "border-forest bg-card" : "border-border bg-card hover:border-forest/40"
              }`}
            >
              <span className="flex w-full items-center gap-2">
                <span
                  className={`inline-flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-xs font-semibold ${
                    on ? "bg-forest text-paper" : done ? "bg-muted-surface text-ink" : "border border-border text-muted-ink"
                  }`}
                >
                  {s.n}
                </span>
                <span className={`h-px flex-1 ${done || on ? "bg-forest/50" : "bg-border"}`} aria-hidden />
              </span>
              <span className={`text-sm font-semibold leading-tight ${on ? "text-ink" : "text-muted-ink group-hover:text-ink"}`}>
                {s.name}
              </span>
            </button>
          );
        })}
      </div>

      <section
        id="stage-panel"
        role="tabpanel"
        aria-labelledby={`stage-tab-${stage.n}`}
        className="mt-4 rounded-lg border border-border bg-card p-4 sm:p-5"
      >
        <p className="text-sm text-muted-ink">
          Stage {stage.n} of {PIPELINE_STAGES.length} · <span className="text-ink">{stage.output}</span>
        </p>
        <ol className="mt-4 grid gap-3 sm:grid-cols-2">
          {stage.steps.map((step) => {
            const { Icon, label } = KIND[step.kind];
            return (
              <li key={step.title} className="rounded-md bg-secondary-surface p-3">
                <div className="flex items-center gap-2">
                  <Icon size={16} aria-hidden className={step.kind === "person" ? "text-forest" : "text-muted-ink"} />
                  <span className="text-sm font-semibold">
                    <span className="sr-only">{label}: </span>
                    {step.title}
                  </span>
                </div>
                <p className="mt-1.5 text-sm leading-snug text-muted-ink">{step.detail}</p>
                <p className="mt-2 flex flex-wrap gap-1">
                  {step.by.map((b) => (
                    <span key={b} className="rounded-full border border-border px-2 py-0.5 text-xs text-muted-ink">
                      {b}
                    </span>
                  ))}
                </p>
              </li>
            );
          })}
        </ol>
        {stage.loop && (
          <p className="mt-4 flex items-start gap-2 text-sm text-muted-ink">
            <RotateCcw size={15} aria-hidden className="mt-0.5 shrink-0" />
            {stage.loop}
          </p>
        )}
      </section>

      <div className="mt-4 flex flex-wrap items-center gap-x-5 gap-y-2 text-xs text-muted-ink" aria-label="Legend">
        {(Object.keys(KIND) as StepKind[]).map((k) => {
          const { Icon, label } = KIND[k];
          return (
            <span key={k} className="inline-flex items-center gap-1.5">
              <Icon size={14} aria-hidden className={k === "person" ? "text-forest" : ""} />
              {label}
            </span>
          );
        })}
        <span className="text-muted-ink">Arrow keys move between stages.</span>
      </div>

      <aside className="mt-8 rounded-lg border border-dashed border-border p-4">
        <p className="text-sm font-semibold">{QUALITY_MODULE.name}</p>
        <p className="mt-1 text-sm text-muted-ink">{QUALITY_MODULE.detail}</p>
        <p className="mt-2 flex flex-wrap gap-1">
          {QUALITY_MODULE.by.map((b) => (
            <span key={b} className="rounded-full border border-border px-2 py-0.5 text-xs text-muted-ink">
              {b}
            </span>
          ))}
        </p>
      </aside>
    </div>
  );
}
