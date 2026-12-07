export const metadata = {
  title: "Synthesis — Living Evidence Synthesis",
  description: "An interactive canvas of the synthesis, embedded from the discourse-graph canvas viewer.",
};

const CANVAS_URL = "https://dg-tldraw-web-view.vercel.app/c/sips2027";

export default function SynthesisPage() {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto flex max-w-[1400px] flex-col gap-3 px-4 py-6 sm:px-6">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h1 className="text-2xl font-semibold">Synthesis</h1>
        <a href={CANVAS_URL} target="_blank" rel="noreferrer" className="text-sm text-forest underline">
          Open the canvas in its own tab
        </a>
      </div>
      <iframe
        src={CANVAS_URL}
        title="Synthesis canvas"
        loading="lazy"
        allow="fullscreen; clipboard-read; clipboard-write"
        className="h-[78vh] min-h-[480px] w-full rounded-lg border border-border bg-card"
      />
    </main>
  );
}
