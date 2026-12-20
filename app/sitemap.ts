import type { MetadataRoute } from "next";
import { ALL_NODES } from "@/lib/data";

import { SITE_URL } from "@/lib/site";

// /narratives is unlisted until its essays are rebuilt from current nodes (2026-12-20).
const PAGES = ["", "/graph", "/synthesis", "/nodes", "/quality", "/prompts", "/review", "/contribute", "/pipeline", "/about"];

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    ...PAGES.map((p) => ({ url: `${SITE_URL}${p}` })),
    ...ALL_NODES.map((n) => ({ url: `${SITE_URL}/nodes/${n.id}` })),
  ];
}
