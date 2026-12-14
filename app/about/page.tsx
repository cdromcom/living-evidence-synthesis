import { getAboutData } from "@/components/about/about-data";
import AboutV1 from "@/components/about/AboutV1";
import AboutV2 from "@/components/about/AboutV2";

export const metadata = {
  title: "About — LIVES",
  description:
    "What LIVES is, how the discourse graph is built from papers, who checks it, and how to read a page.",
};

// Two design directions on one build for JP to compare (2026-12-13):
// /about or /about?v=1 is "One claim, drawn"; /about?v=2 is "From paper to page".
export default async function AboutPage({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>;
}) {
  const { v } = await searchParams;
  const data = getAboutData();
  return v === "2" ? <AboutV2 data={data} /> : <AboutV1 data={data} />;
}
