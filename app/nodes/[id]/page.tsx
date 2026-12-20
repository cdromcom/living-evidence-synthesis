import { notFound } from "next/navigation";
import {
  ALL_NODES,
  getInboundEdges,
  getNodeById,
  getOutboundEdges,
  getReportingCompliance,
  getParentSource,
  NODE_TYPE_LABELS,
} from "@/lib/data";
import { RAIL_TABLE_IDS, renderMarkdown, splitRailTables, type RailTable } from "@/lib/markdown";
import NodeLayout from "@/components/NodeLayout";
import NodeTypeBadge from "@/components/NodeTypeBadge";
import StatusBadge from "@/components/StatusBadge";
import LiveNodeStatus from "@/components/LiveNodeStatus";
import KeyResultStat from "@/components/KeyResultStat";
import ClaimResultsPlot, { type ClaimResultRow } from "@/components/ClaimResultsPlot";
import { extractKeyResult } from "@/lib/keyResult";
import LinkedNodes from "@/components/LinkedNodes";
import NodePageShortcuts from "@/components/NodePageShortcuts";
import AboutNode from "@/components/AboutNode";
import SourceToc from "@/components/SourceToc";
import ReviewWidget from "@/components/ReviewWidget";
import NodeArticle from "@/components/NodeArticle";
import TopBadges from "@/components/TopBadges";
// Hidden for now (JP, 2026-12-07); restore together with the <SourceCredibility> block below.
// import SourceCredibility from "@/components/SourceCredibility";
import SourceCitation from "@/components/SourceCitation";
import PromptDetail from "@/components/PromptDetail";
import { promptBlockHtml } from "@/lib/promptBlock";
import ClaimTruthValue from "@/components/ClaimTruthValue";
import CaveatMeta from "@/components/CaveatMeta";
import RetiredNodePage from "@/components/RetiredNodePage";
import { RETIRED_NODES, getRetiredNode } from "@/lib/retired";

export function generateStaticParams() {
  // Retired IDs get a page too, so old links and old review verdicts never open a 404 (design review fix 1, 2026-12-20).
  return [...ALL_NODES.map((n) => ({ id: n.id })), ...RETIRED_NODES.map((r) => ({ id: r.id }))];
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;
  const node = getNodeById(id);
  if (!node) {
    const retired = getRetiredNode(id);
    return retired
      ? { title: `${id} (retired): ${retired.title}`, robots: { index: false } }
      : { title: "Node not found" };
  }
  const titleText =
    node.type === "SRC" && typeof node.extras.apaTitle === "string" && node.extras.apaTitle
      ? (node.extras.apaTitle as string)
      : node.title;
  const typeLabel = NODE_TYPE_LABELS[node.type];
  return {
    title: `${node.id}: ${titleText}`,
    description: `${typeLabel} node ${node.id} in the Living Evidence Synthesis discourse graph: ${titleText}`.slice(0, 300),
    alternates: { canonical: `/nodes/${node.id}` },
  };
}

const EXTRA_LABELS: Record<string, string> = {
  rating: "Rating",
};

function formatDate(d: string | null) {
  if (!d) return null;
  try {
    return new Date(d).toISOString().slice(0, 10);
  } catch {
    return d;
  }
}

export default async function NodeDetailPage({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;
  const node = getNodeById(id);
  if (!node) {
    const retired = getRetiredNode(id);
    if (retired) return <RetiredNodePage retired={retired} />;
    notFound();
  }

  const inbound = getInboundEdges(node.id);
  // Headline numbers (design review fix 6, 2026-12-20): an evidence page's own result, and on a
  // claim page every supporting or refuting evidence item's result on one axis.
  const keyResult = node.type === "EVD" ? extractKeyResult(node.bodyMarkdown) : null;
  const claimRows: ClaimResultRow[] =
    node.type === "CLM"
      ? inbound
          .filter((e) => (e.type === "supports" || e.type === "refutes") && e.from.startsWith("EVD-"))
          .flatMap((e) => {
            const evd = getNodeById(e.from);
            const result = evd ? extractKeyResult(evd.bodyMarkdown) : null;
            return evd && result ? [{ id: evd.id, title: evd.title, stance: e.type as "supports" | "refutes", result }] : [];
          })
      : [];
  const outbound = getOutboundEdges(node.id);
  // EVD pages show their parent paper's prompts; SRC pages show their own.
  const promptSourceId = node.type === "EVD" ? getParentSource(node.id)?.id ?? null : null;
  // On an Evidence page the prompts belong beside the Procedure that used them,
  // so they are injected into the article rather than stacked above it.
  const procedureBlock = promptSourceId
    ? promptBlockHtml(promptSourceId, { inherited: true })
    : "";
  // On a Source page whose Methods field list has an "At a glance" entry
  // (i.e. it has a diagram), the prompt belongs beside that diagram's own
  // prompt-template step rather than stacked above the abstract; see
  // lib/markdown.ts's insertBeforeAtAGlance. Sources without one keep the
  // prompt block at the top of the page (rendered by <PromptDetail> below).
  const hasAtAGlance = node.type === "SRC" && /\*\*At a glance\.?\*\*/i.test(node.bodyMarkdown);
  const atAGlanceBlock = hasAtAGlance ? promptBlockHtml(node.id) : "";
  const rendered = renderMarkdown(node.bodyMarkdown, node.type, procedureBlock, atAGlanceBlock, node.title);
  const { aiUse, properties } = rendered;
  // The Quality signals, Quality appraisal and TRIPOD-LLM tables leave the
  // article and open in the right sidebar (JP, 2026-12-13). An Evidence page
  // shows its source's tables there, and its links to the source's tables
  // become in-page links that open the sidebar.
  let html = rendered.html;
  let railTables: RailTable[] = [];
  if (node.type === "SRC") {
    ({ html, tables: railTables } = splitRailTables(html));
  } else if (node.type === "EVD") {
    const source = getParentSource(node.id);
    if (source) {
      railTables = splitRailTables(renderMarkdown(source.bodyMarkdown, "SRC", "", "", source.title).html).tables;
      const base = `/nodes/${source.id}`;
      html = html
        .replace(new RegExp(`href="${base}#((?:qa-|tripod-|quality-)[^"]*)"`, "g"), 'href="#$1"')
        // Links to the source page whose text names one of its tables.
        .replace(/<a\b[^>]*>[\s\S]*?<\/a>/g, (a) => {
          if (!a.includes(`href="${base}"`)) return a;
          const text = a.replace(/<[^>]+>/g, "");
          const id = /TRIPOD-LLM table/i.test(text) ? "tripod-llm-reporting" : /quality appraisal table/i.test(text) ? "quality-appraisal" : null;
          return id ? a.replace(`href="${base}"`, `href="#${id}"`) : a;
        });
    }
  }
  const toc = rendered.toc.filter((t) => !RAIL_TABLE_IDS.includes(t.id));
  const HANDLED_EXTRA_KEYS = new Set([
    "doi",
    "sourceUrl",
    "critiqueStatus",
    "critiqueNote",
    "authors",
    "authorTrackRecord",
    "authorTrackRecordChecked",
    "authorTrackRecordNote",
    "pubType",
    "selfCitationRate",
    "selfCitationChecked",
    "doajListed",
    "citationCount",
    "citationCountSource",
    "predatoryPublisherFlag",
    "predatoryPublisherNote",
    "pubpeerCommentCount",
    "pubpeerUrl",
    "crossNodeChecked",
    "crossNodeCorroborated",
    "nameConsistency",
    "nameConsistencyNote",
    "apaTitle",
    "apaContainer",
    "apaYear",
    "apaVolume",
    "apaIssue",
    "apaPages",
    "apaArticleNumber",
    "apaLandingUrl",
    "apaAuthors",
    "peerReviewStatus",
    "peerReviewNote",
    "peerReviewUrl",
    "citekey",
    "truthValue",
    "truthValueRatedBy",
    "caveatType",
    "severity",
    "rating",
    "curatedWithModel",
    "curatedWithModelDate",
    "appraisalOverall",
    "tripodLlmPct",
  ]);
  // SRC nodes are filed under their citekey ("@louAAAR10AssessingAIs2025")
  // so coding agents and the maintainer can find them by exact match; that's
  // useful in the vault, but it's not a title. Show the real paper title
  // (already used by SourceCitation's APA line) to actual page viewers instead.
  const displayTitle =
    node.type === "SRC" && typeof node.extras.apaTitle === "string" && node.extras.apaTitle
      ? (node.extras.apaTitle as string)
      : node.title;
  const truthValue = node.extras.truthValue as number | undefined;
  const caveatSeverity = node.extras.severity as "low" | "moderate" | "high" | undefined;
  const caveatType = node.extras.caveatType as "author-stated" | "inferred" | undefined;
  const rating = node.extras.rating as number | undefined;
  const extraEntries = Object.entries(node.extras).filter(
    ([k, v]) => v !== undefined && v !== null && v !== "" && !HANDLED_EXTRA_KEYS.has(k)
  );
  const hasCritiqueStatus = Boolean(node.extras.critiqueStatus);
  const hasTripodCompliance = Boolean(getReportingCompliance(node.id));
  const curatedWithModel = node.extras.curatedWithModel as string | undefined;
  const curatedWithModelDate = node.extras.curatedWithModelDate as string | undefined;
  const hasReferences = Boolean(hasCritiqueStatus || hasTripodCompliance || curatedWithModel);

  return (
    <main id="main-content" tabIndex={-1} className="py-10">
      {/* Two columns on wide screens (JP, 2026-12-13): a reading column that
          takes the width the slim right rail leaves (text lines stay at 40rem), inside Header.tsx's own container
          (mx-auto max-w-6xl px-4 sm:px-6) so the title lines up with the logo. */}
      <div className="mx-auto max-w-6xl px-4 sm:px-6">
      <NodeLayout
        tables={railTables}
        rail={
          <>
            <ReviewWidget nodeId={node.id} nodeTitle={displayTitle} />
            <LinkedNodes nodeId={node.id} inbound={inbound} outbound={outbound} />
            <NodePageShortcuts />
          </>
        }
      >
      <div className="mb-2 flex flex-wrap items-center gap-2">
        <NodeTypeBadge type={node.type} id={node.id} />
        <StatusBadge status={node.curationStatus} />
        <LiveNodeStatus nodeId={node.id} />
        {typeof rating === "number" && (
          <span
            title="Curator-assigned rating"
            className="inline-flex items-center rounded-full border border-border px-2 py-0.5 text-xs font-medium text-ink/70"
          >
            Rating {rating}
          </span>
        )}
      </div>
      <h1 className="type-title max-w-3xl font-semibold text-ink">
        {displayTitle}
      </h1>

      {node.type === "CLM" && (
        <div className="mt-3">
          <ClaimTruthValue
            value={typeof truthValue === "number" ? truthValue : null}
            ratedBy={typeof node.extras.truthValueRatedBy === "string" ? node.extras.truthValueRatedBy : null}
          />
        </div>
      )}
      {keyResult && <KeyResultStat result={keyResult} />}
      {claimRows.length > 0 && <ClaimResultsPlot rows={claimRows} />}
      <CaveatMeta severity={caveatSeverity} caveatType={caveatType} />

      {/* Quality signals only for sources and evidence (JP, 2026-12-07): a claim, caveat or question can span several papers, so one paper's signals do not describe it. */}
      {/* One row of quiet toggles (JP, 2026-12-13): "Show Citation" on Source
          pages and "Show Quality Signals"; each opens its panel on a full-width
          line below the row. */}
      <div className="mt-3 flex flex-wrap items-center gap-2 empty:hidden">
        <SourceCitation node={node} />
        {(node.type === "SRC" || node.type === "EVD") && <TopBadges node={node} />}
      </div>
      {/* Hidden for now (JP, 2026-12-07): the Altmetric, Current status, Open peer review and PubPeer cards are not complete. Restore by uncommenting this block and the import at the top.
      <SourceCredibility node={node} />
      */}

      {/* What the paper actually typed at the model, on demand. On a Source
          page these are its own; on an Evidence page they come from the paper
          the evidence was read out of, which is the same question a reader has
          when weighing that finding. */}
      {/* Moved into the Tools table of Methods (Type "Prompts") on load; see
          movePromptsIntoTools in components/NodeArticle.tsx (JP, 2026-12-13). */}
      {node.type === "SRC" && !hasAtAGlance && (
        <div id="src-prompts" hidden>
          <PromptDetail srcId={node.id} bare />
        </div>
      )}

      {extraEntries.length > 0 && (
        <dl className="mt-4 grid grid-cols-2 gap-x-6 gap-y-1 text-xs sm:grid-cols-3">
          {extraEntries.map(([k, v]) => (
            <div key={k}>
              <dt className="text-muted-ink">{EXTRA_LABELS[k] || k}</dt>
              <dd className="mono font-medium">{String(v)}</dd>
            </div>
          ))}
        </dl>
      )}
        <div className="mt-8">
        <NodeArticle html={html} />
        </div>
        <AboutNode
          aiUse={aiUse}
          properties={properties}
          created={formatDate(node.created)}
          updated={formatDate(node.updated)}
          references={hasReferences ? (
            <ol className="max-w-[36em] list-decimal space-y-3 pl-4 text-sm [overflow-wrap:anywhere]">
              {hasCritiqueStatus && (
                <li className="leading-relaxed text-ink/80">
                  Retraction/correction status checked against Crossref (which now includes the
                  Retraction Watch database) or DataCite for arXiv preprints, at curation time, not a
                  live guarantee; verify independently before relying on it.
                </li>
              )}
              {hasTripodCompliance && (
                <li className="leading-relaxed text-ink/80">
                  Gallifant, J., Afshar, M., et al.{" "}
                  <a
                    href="https://www.nature.com/articles/s41591-024-03425-5"
                    className="underline hover:text-forest"
                  >
                    (2025). The TRIPOD-LLM reporting guideline for studies using large language
                    models. <em>Nature Medicine</em>, 31, 60–69.
                  </a>{". "}
                  Transparency, Openness, and reporting-compliance sections above are scored against
                  this checklist.
                </li>
              )}
              {curatedWithModel && (
                <li className="leading-relaxed text-ink/80">
                  Trust-signal analysis on this page was curated with {curatedWithModel}
                  {curatedWithModelDate ? `, ${curatedWithModelDate}` : ""}, an AI assistant, not an
                  independent human reviewer; verify anything load-bearing.
                </li>
              )}
            </ol>
          ) : null
}
        />
      </NodeLayout>
      </div>
      {/* After the article in the Tab order; fixed to the left edge on screen. */}
      <SourceToc items={[...toc, { id: "about-node", level: 2, text: "About this node" }]} />
    </main>
  );
}
