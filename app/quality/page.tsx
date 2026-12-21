import { getNodesByType, getParentSource } from "@/lib/data";
import { QUALITY_COLUMNS } from "@/lib/qualityColumns";
import EvidenceQualityTable, { type QualityRow } from "@/components/EvidenceQualityTable";
import InfoTip from "@/components/InfoTip";

export const metadata = {
  title: "Evidence Quality | Living Evidence Synthesis",
  description:
    "Quality and trust signals for each evidence node, side by side.",
};

export default function EvidenceQualityPage() {
  const evds = getNodesByType("EVD");

  const rows: QualityRow[] = evds.map((evd) => {
    const src = getParentSource(evd.id);
    const signalSource = src ?? evd;
    const values = Object.fromEntries(
      QUALITY_COLUMNS.map((c) => [c.id, c.value(evd, signalSource)])
    );
    return { evdId: evd.id, evdTitle: evd.title, srcId: src?.id ?? null, values };
  });
  const allColumns = QUALITY_COLUMNS.map(({ id, label, group, defaultVisible }) => ({ id, label, group, defaultVisible }));

  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-10 sm:px-6">
      {/* The explanation sits in a tooltip, in two short paragraphs, not under the title (JP, 2026-12-21). */}
      <div className="flex items-center gap-2">
        <h1 className="type-title font-semibold">Evidence Quality</h1>
        <InfoTip label="About this table" width="24rem">
          <span className="block">
            One row per Evidence node ({evds.length} total). Transparency and the four Validity domains are judged per
            finding; every other column is a signal about the source paper as a whole, inherited from its parent Source.
          </span>
          <span className="mt-2 block">
            Sort any column by clicking its header, filter with the search box, add or remove columns, and export the
            current view. Click any Evidence, Source, or Evidence Pattern cell to open its full page.
          </span>
        </InfoTip>
      </div>

      <EvidenceQualityTable rows={rows} allColumns={allColumns} />
    </main>
  );
}
