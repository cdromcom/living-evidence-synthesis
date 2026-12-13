import { getHomeData } from "@/components/home/home-data";
import HomePageContent from "@/components/home/HomeCharts";

// Homepage, Option B (JP, 2026-12-13): research question, node counts as a
// stacked bar, links and sources-by-year charts, and the top claims as cards.
// Static: no search params, so the page is built once per deploy.
export default function HomePage() {
  return <HomePageContent data={getHomeData()} />;
}
