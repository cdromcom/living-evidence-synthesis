import { ALL_NODES } from "@/lib/data";

// Compact index for the header search (components/SearchPalette.tsx): only
// what Fuse searches and what a result row shows. Built once at build time,
// fetched by the browser the first time search is opened, so the full graph
// is not in every page's JavaScript.
export const dynamic = "force-static";

export type SearchIndexEntry = { id: string; type: string; title: string; tags: string[] };

export function GET() {
  const index: SearchIndexEntry[] = ALL_NODES.map((n) => ({ id: n.id, type: n.type, title: n.title, tags: n.tags }));
  return Response.json(index);
}
