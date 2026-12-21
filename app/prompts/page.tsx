import PromptTacticsExplorer from "@/components/PromptTacticsExplorer";
import { PROMPT_TACTICS, PROMPT_DIMENSIONS, type PromptTactics, type PromptDimension } from "@/lib/promptTactics";
import generated from "@/lib/promptTactics.generated.json";
import { ALL_NODES } from "@/lib/data";

export const metadata = {
  title: "Prompting across sources | Living Evidence Synthesis",
  description:
    "How the 27 source papers actually prompted their LLMs, coded across eleven dimensions with the prompt each paper reports.",
};

type Generated = {
  srcId: string; author: string; year: number | null; tactics: PromptDimension[]; temperature: string | null;
  prompt: string; reading: string; quotes: Record<string, { quote: string; locator: string }>;
};

/** Model coding from vault/pipeline/scripts/prompt_tactics.py, shaped like the hand coding. */
function fromGenerated(g: Generated): PromptTactics {
  const label = (k: string) => PROMPT_DIMENSIONS.find((d) => d.key === k)?.label ?? k;
  const quotes = Object.entries(g.quotes ?? {});
  return {
    srcId: g.srcId, author: g.author, year: g.year, tactics: g.tactics, temperature: g.temperature,
    prompt: g.prompt, reading: g.reading, locator: quotes[0]?.[1].locator ?? "",
    prompts: quotes.map(([k, q]) => ({ item: k, label: label(k), text: q.quote, locator: q.locator || null })),
  };
}

export default function PromptTacticsPage() {
  // Most of these sources come from the first corpus and were retired when it was extracted again
  // (2026-12-20 review: "Prompts says 27 sources while the home page says 36"). Say so plainly.
  const current = new Set(ALL_NODES.map((n) => n.id));
  const totalSources = ALL_NODES.filter((n) => n.type === "SRC").length;
  // Once the model coding covers every current source, the page switches to it (JP, 2026-12-21: code the 33 current sources).
  const gen = (generated as Generated[]).filter((g) => current.has(g.srcId));
  const modelCoded = totalSources > 0 && gen.length === totalSources;
  const rows: PromptTactics[] = modelCoded ? gen.map(fromGenerated) : PROMPT_TACTICS;
  const inGraph = rows.filter((r) => current.has(r.srcId)).length;
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
      <p className="mb-3 text-xs font-semibold uppercase tracking-wide text-muted-ink">
        Methods audit
      </p>
      <h1 className="type-title max-w-[22ch] font-semibold">
        Prompting across sources
      </h1>
      {/* Two short lines in place of three paragraphs (JP, 2026-12-20). */}
      <p className="mt-3 max-w-[40em] leading-relaxed text-muted-ink">
        How {rows.length} studies prompted their LLMs, coded on eleven tactics. Most ask once, zero-shot, and few
        treat how they ask as something to test.
      </p>
      <p role="note" className="mt-2 max-w-[40em] text-sm text-muted-ink">
        {modelCoded
          ? `Coded by two models from TRIPOD-LLM items 9a, 6c and 6d and the Methods, each tactic backed by a quote; a third settles disagreements. All ${totalSources} current sources.`
          : `Coded by hand from TRIPOD-LLM items 9a, 6c and 6d; a tactic counts only where the paper states it. ${inGraph} of these ${rows.length} sources are in the current graph of ${totalSources}, and the audit will be redone on the current sources.`}
      </p>

      <PromptTacticsExplorer rows={rows} />
    </main>
  );
}
