import Link from "next/link";
import { Network } from "lucide-react";

const METHOD_SOURCE_URL =
  "https://github.com/oasisresearchlab/language-and-health-open-synthesis/tree/review-app-prototype/discourse-extraction";

function GithubIcon({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" className={className}>
      <path
        fillRule="evenodd"
        clipRule="evenodd"
        d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.531 1.032 1.531 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0 1 12 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.847-2.339 4.695-4.566 4.943.359.31.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.02 10.02 0 0 0 22 12.017C22 6.484 17.522 2 12 2z"
      />
    </svg>
  );
}

export default function Footer() {
  return (
    <footer className="mt-16 border-t border-border bg-paper">
      <div className="mx-auto flex max-w-6xl flex-col gap-6 px-4 py-8 text-sm text-muted-ink sm:flex-row sm:items-start sm:justify-between sm:gap-12 sm:px-6 max-sm:pb-20">
        <div className="max-w-md space-y-2">
          <p>
            A living, human-AI synthesis of the evidence on whether LLMs can
            be used for scientific peer review and evidence appraisal,
            published as a discourse graph.
          </p>
        </div>

        <nav aria-label="Footer" className="grid grid-flow-col grid-rows-3 gap-x-10 gap-y-1.5">
          <Link href="/about" className="transition-colors hover:text-ink">
            What is a discourse graph?
          </Link>
          <Link href="/pipeline" className="transition-colors hover:text-ink">
            Data pipeline
          </Link>
          <Link href="/nodes" className="transition-colors hover:text-ink">
            Browse all nodes
          </Link>
          {/* No prefetch: /graph loads the whole graph (about 4 MB), which every page would otherwise download in the background. */}
          <Link href="/graph" prefetch={false} className="inline-flex items-center gap-1.5 transition-colors hover:text-ink">
            {/* The same network icon as Graph in the menu (JP, 2026-12-21). */}
            <Network className="h-3.5 w-3.5" aria-hidden />
            Discourse graph
          </Link>
          <a
            href={METHOD_SOURCE_URL}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 transition-colors hover:text-ink"
          >
            <GithubIcon className="h-3.5 w-3.5" />
            Methodology source<span className="sr-only"> (GitHub, opens in a new tab)</span>
          </a>
          <a
            href="https://github.com/cdromcom/living-evidence-synthesis/issues"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 transition-colors hover:text-ink"
          >
            <GithubIcon className="h-3.5 w-3.5" />
            Suggest Edit<span className="sr-only"> (GitHub issues, opens in a new tab)</span>
          </a>
        </nav>
      </div>
    </footer>
  );
}
