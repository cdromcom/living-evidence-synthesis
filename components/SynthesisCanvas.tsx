const CANVAS_URL = "https://dg-tldraw-web-view.vercel.app/c/sips2027";

export default function SynthesisCanvas() {
  return (
    <iframe
      src={CANVAS_URL}
      title="Synthesis canvas"
      allow="fullscreen; clipboard-read; clipboard-write"
      className="block w-full border-0 bg-card"
      style={{ height: "calc(100dvh - 3.5rem)" }}
    />
  );
}
