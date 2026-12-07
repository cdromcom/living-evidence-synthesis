import SynthesisCanvas from "@/components/SynthesisCanvas";

export const metadata = {
  title: "Synthesis — LIVES",
  description: "An interactive canvas of the synthesis, embedded from the discourse-graph canvas viewer.",
};

export default function SynthesisPage() {
  return (
    <main id="main-content" tabIndex={-1}>
      <h1 className="sr-only">Synthesis</h1>
      <SynthesisCanvas />
    </main>
  );
}
