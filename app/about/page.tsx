import { getAboutData } from "@/components/about/about-data";
import AboutV1 from "@/components/about/AboutV1";

export const metadata = {
  title: "About — LIVES",
  description:
    "What LIVES is, how the discourse graph is built from papers, who checks it, and how to read a page.",
};

// Direction 1, "One claim, drawn" (JP, 2026-12-13).
export default function AboutPage() {
  return <AboutV1 data={getAboutData()} />;
}
