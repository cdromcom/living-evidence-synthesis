import PipelineExplorer from "@/components/PipelineExplorer";
import { PIPELINE_FACTS } from "@/lib/pipeline-stages";

export const metadata = {
  title: "Data pipeline | Living Evidence Synthesis",
  description:
    "How papers become nodes: extraction, curation, review, and publication of the evidence graph.",
};

// The page shows the pipeline as six stages you can step through (lib/pipeline-stages.ts), in place
// of the long Welcome.md section and its Mermaid diagram (JP, 2026-12-20).
export default function PipelinePage() {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-4xl px-4 py-10 sm:px-6">
      <h1 className="type-title font-semibold">From PDFs to the evidence graph</h1>
      <p className="mt-3 max-w-2xl text-muted-ink">
        Models read and draft, scripts check, and a person signs off before anything is published.
      </p>
      <dl className="mt-6 flex flex-wrap gap-x-10 gap-y-3">
        {PIPELINE_FACTS.map((f) => (
          <div key={f.label}>
            <dt className="sr-only">{f.label}</dt>
            <dd className="text-2xl font-semibold tabular-nums">{f.value}</dd>
            <dd className="text-sm text-muted-ink">{f.label}</dd>
          </div>
        ))}
      </dl>
      <PipelineExplorer />
    </main>
  );
}
