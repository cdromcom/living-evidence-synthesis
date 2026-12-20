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
      <p className="mt-3 max-w-[36em] text-sm leading-relaxed text-muted-ink">
        Every source in the corpus asks an LLM to appraise a paper. Almost none of them treat{" "}
        <strong className="text-ink">how they ask</strong> as a variable. This grid pulls the
        prompting method out of all {PROMPT_TACTICS.length} sources and sorts it along eleven
        dimensions, so the design space the literature has actually explored, and the parts it has
        left untouched, are visible at once.
      </p>
      <p className="mt-4 max-w-[36em] border-t border-border pt-3 text-sm leading-relaxed text-muted-ink">
        Coded by hand from each source’s TRIPOD-LLM item 9a (prompt design), 6c (inference
        settings) and 6d (output), cross-checked against its Methods section. Quotes are verbatim.
        Coding is conservative: a tactic is marked only where the source states it, so &ldquo;not
        used&rdquo; and &ldquo;not reported&rdquo; collapse into the same mark. Click any source for
        the evidence behind its row.
      </p>
      <p role="note" className="mt-3 max-w-[36em] text-sm leading-relaxed text-muted-ink">
        This audit covers the {PROMPT_TACTICS.length} sources of the first corpus. {inGraph} of them are in the current
        graph of {totalSources} sources; the others were retired when the corpus was extracted again, and their links open a
        short page about the retired source. The audit will be redone on the current sources.
      </p>

      <PromptTacticsExplorer rows={PROMPT_TACTICS} />
    </main>
  );
}
