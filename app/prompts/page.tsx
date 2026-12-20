import PromptTacticsExplorer from "@/components/PromptTacticsExplorer";
import { PROMPT_TACTICS } from "@/lib/promptTactics";
import { ALL_NODES } from "@/lib/data";

export const metadata = {
  title: "Prompt Tactics | Living Evidence Synthesis",
  description:
    "How the 27 source papers actually prompted their LLMs, coded across eleven dimensions with the prompt each paper reports.",
};

export default function PromptTacticsPage() {
  // Most of these sources come from the first corpus and were retired when it was extracted again
  // (2026-12-20 review: "Prompts says 27 sources while the home page says 36"). Say so plainly.
  const current = new Set(ALL_NODES.map((n) => n.id));
  const inGraph = PROMPT_TACTICS.filter((r) => current.has(r.srcId)).length;
  const totalSources = ALL_NODES.filter((n) => n.type === "SRC").length;
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
      <p className="mb-3 text-xs font-semibold uppercase tracking-wide text-muted-ink">
        Methods audit
      </p>
      <h1 className="type-title max-w-[22ch] font-semibold">
        Prompt tactics across {PROMPT_TACTICS.length} reviews
      </h1>
      {/* Two short lines in place of three paragraphs (JP, 2026-12-20). */}
      <p className="mt-3 max-w-[40em] leading-relaxed text-muted-ink">
        How {PROMPT_TACTICS.length} studies prompted their LLMs, coded on eleven tactics. Most ask once, zero-shot, and few
        treat how they ask as something to test.
      </p>
      <p role="note" className="mt-2 max-w-[40em] text-sm text-muted-ink">
        Coded by hand from TRIPOD-LLM items 9a, 6c and 6d; a tactic counts only where the paper states it. {inGraph} of
        these {PROMPT_TACTICS.length} sources are in the current graph of {totalSources}, and the audit will be redone on
        the current sources.
      </p>

      <PromptTacticsExplorer rows={PROMPT_TACTICS} />
    </main>
  );
}
