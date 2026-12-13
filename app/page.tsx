import Link from "next/link";
import { getBestSupportedClaims, getCounts } from "@/lib/data";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import { NODE_TYPE_LABELS, NODE_TYPE_PLURAL } from "@/lib/ui";
import { getHomeData } from "@/components/home/home-data";
import HomeDirectionA from "@/components/home/HomeDirectionA";
import HomeDirectionB from "@/components/home/HomeDirectionB";
import HomeDirectionC from "@/components/home/HomeDirectionC";

// The project's overarching research question. Source: the `overarchingRQ`
// frontmatter field that all 50 QUE files in the vault carry
// (~/living-synthesis/sysrev/dgraph/questions/*.md), which links to
// sysrev/indexes/QUE - How accurately, quickly and cost-effectively can AI
// models evaluate scholarly work in benchmarks. The graph build does not carry
// this field as data, so it is copied here; update it if the vault changes.
const OVERARCHING_RQ =
  "How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?";

// Design directions for comparison (2026-12-13): ?d=a editorial, ?d=b
// data-forward, ?d=c atlas. With no parameter the current homepage renders.
export default async function HomePage({ searchParams }: PageProps<"/">) {
  const d = (await searchParams).d;
  if (d === "a") return <HomeDirectionA data={getHomeData()} />;
  if (d === "b") return <HomeDirectionB data={getHomeData()} />;
  if (d === "c") return <HomeDirectionC data={getHomeData()} />;
  return <CurrentHome />;
}

function CurrentHome() {
  const counts = getCounts();
  const bestSupported = getBestSupportedClaims(6);
  const statTypes: (keyof typeof counts)[] = ["QUE", "CLM", "EVD", "CVT", "SRC"];

  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-12 sm:px-6">
      <section className="max-w-5xl">
        {/* The question is long: 32 px on phones keeps it to four lines, and
            "cost-effectively" never splits at its hyphen. */}
        <h1 className="text-[32px] font-semibold leading-[1.1] tracking-[-0.025em] text-balance sm:text-5xl">
          {OVERARCHING_RQ.split("cost-effectively").map((part, i) =>
            i === 0 ? part : (
              <span key={i}>
                <span className="whitespace-nowrap">cost-effectively</span>
                {part}
              </span>
            ),
          )}
        </h1>
        <div className="mt-8 flex flex-wrap gap-3">
          {/* No prefetch: /graph loads the whole graph (about 4 MB). */}
          <Link
            href="/graph"
            prefetch={false}
            className="rounded-md bg-forest px-4 py-2 text-sm font-medium text-paper transition-opacity hover:opacity-90"
          >
            Explore the graph
          </Link>
          <Link
            href="/nodes"
            className="rounded-md border border-border px-4 py-2 text-sm font-medium hover:bg-muted-surface"
          >
            Browse all nodes
          </Link>
        </div>
      </section>

      <section className="mt-14" aria-labelledby="corpus-heading">
        <h2 id="corpus-heading" className="type-h2 font-semibold">
          What we know now
        </h2>
        <p className="mt-1 text-sm text-muted-ink">
          Each level supports the one before it: evidence backs claims, claims answer questions, and caveats qualify evidence.
        </p>
        <ul className="mt-5 flex flex-wrap gap-x-6 gap-y-2 sm:gap-x-10">
          {statTypes.map((type) => (
            <li key={type}>
              <Link href={`/nodes?type=${type}`} className="group flex items-baseline gap-2">
                <span className="font-heading text-[32px] font-semibold leading-none">{counts[type]}</span>
                <span className="text-[15px] text-muted-ink group-hover:text-ink group-hover:underline">
                  {NODE_TYPE_PLURAL[type].toLowerCase()}
                </span>
              </Link>
            </li>
          ))}
        </ul>
      </section>

      <section className="mt-14">
        <h2 className="type-h2 font-semibold text-ink">
          Claims with the most supporting evidence
        </h2>
        {/* Cards, as before the Option A redesign (JP, 2026-12-13); the evidence count is hidden. */}
        <ol className="mt-4 space-y-3">
          {bestSupported.map(({ node }, idx) => (
            <li key={node.id}>
              <Link
                href={`/nodes/${node.id}`}
                className="flex items-start gap-4 rounded-lg border border-border bg-card p-4 transition-colors hover:border-forest/40"
              >
                <span className="mono w-6 shrink-0 pt-0.5 text-right text-muted-ink">
                  {idx + 1}
                </span>
                <div className="min-w-0 flex-1">
                  <div className="mb-1 flex items-center gap-2">
                    <NodeTypeBadge type={node.type} />
                    <span className="mono text-xs text-muted-ink" title={`${NODE_TYPE_LABELS[node.type]} node ${node.id}`}>
                      {node.id}
                    </span>
                  </div>
                  <p className="font-medium leading-normal">{node.title}</p>
                </div>
              </Link>
            </li>
          ))}
        </ol>
      </section>

      <section className="mt-14 grid gap-3 sm:grid-cols-2">
        {[
          // Hidden (JP, 2026-12-07): the Narratives card, replaced by the Synthesis canvas in the top menu.
          // {
          // href: "/narratives",
          // title: "Narratives",
          // body: "Hand-composed essays reading through the strongest findings, citing directly into the graph.",
          // },
          {
            href: "/review",
            title: "Review status",
            body: "Curation-status breakdown per node type, plus the ✓ ✎ ✗ ⟳ verdict vocabulary.",
          },
          {
            href: "/about",
            title: "About the method",
            body: "How discourse nodes are extracted, and how human-AI teaming curates them.",
          },
        ].map((c) => (
          <Link
            key={c.href}
            href={c.href}
            className="rounded-lg border border-border bg-card p-5 transition-colors hover:border-forest/40"
          >
            <h3 className="type-h3 font-semibold">{c.title}</h3>
            <p className="mt-1.5 text-sm text-muted-ink">{c.body}</p>
          </Link>
        ))}
      </section>
    </main>
  );
}
