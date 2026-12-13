import Link from "next/link";

/** Keeps "cost-effectively" from splitting at its hyphen. */
export function QuestionText({ text }: { text: string }) {
  return (
    <>
      {text.split("cost-effectively").map((part, i) =>
        i === 0 ? (
          part
        ) : (
          <span key={i}>
            <span className="whitespace-nowrap">cost-effectively</span>
            {part}
          </span>
        ),
      )}
    </>
  );
}

export function HeroButtons({ className = "" }: { className?: string }) {
  return (
    <div className={`flex flex-wrap gap-3 ${className}`}>
      {/* No prefetch: /graph loads the whole graph (about 4 MB). */}
      <Link
        href="/graph"
        prefetch={false}
        className="rounded-md bg-forest px-4 py-2 text-[15px] font-medium text-paper transition-opacity hover:opacity-90"
      >
        Explore the graph
      </Link>
      <Link href="/nodes" className="rounded-md border border-border px-4 py-2 text-[15px] font-medium hover:bg-muted-surface">
        Browse all nodes
      </Link>
    </div>
  );
}
