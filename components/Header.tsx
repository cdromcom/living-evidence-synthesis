import Link from "next/link";
import { Turtle } from "lucide-react";
import ThemeToggle from "./ThemeToggle";
import AuthStatus from "./AuthStatus";
import SearchPalette from "./SearchPalette";
import MobileNav from "./MobileNav";
import NavIcon from "./NavIcon";

const METHOD_SOURCE_URL =
  "https://github.com/oasisresearchlab/language-and-health-open-synthesis/tree/review-app-prototype/discourse-extraction";

const NAV = [
  { href: "/graph", label: "Graph" },
  // The node list, beside the graph it lists (JP, 2026-12-13).
  { href: "/nodes", label: "List" },
  // Narratives hidden (JP, 2026-12-07): replaced by Synthesis, an embedded canvas (https://dg-tldraw-web-view.vercel.app/c/sips2027).
  // { href: "/narratives", label: "Narratives" },
  { href: "/synthesis", label: "Synthesis" },
  // Quality and Prompts back in the menu (design review fix 8, JP, 2026-12-20): the sortable
  // power view and the best data display on the site were reachable only by URL.
  // Pipeline is linked from About; Narratives stays out until its essays are rebuilt from current nodes.
  { href: "/quality", label: "Quality" },
  { href: "/prompts", label: "Prompts" },
  { href: "/review", label: "Review" },
  { href: "/contribute", label: "Contribute" },
  { href: "/about", label: "About" },
];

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

export default function Header() {
  return (
    <header className="relative border-b border-border bg-paper">
      {/* Logo pinned to the far left; on wide screens the menu and buttons sit in
          the centred 72rem column, as on the rest of the page. */}
      <div className="flex h-14 items-center gap-3 px-4 sm:px-6 min-[1280px]:grid min-[1280px]:grid-cols-[minmax(max-content,1fr)_minmax(0,72rem)_minmax(0,1fr)] min-[1280px]:gap-6">
        <Link
          href="/"
          className="flex min-w-0 items-center gap-2 justify-self-start font-heading text-base font-semibold tracking-tight"
        >
          <Turtle className="h-5 w-5 shrink-0 text-forest" aria-hidden />
          <span>LIVES</span>
        </Link>

        <div className="contents min-[1280px]:flex min-[1280px]:items-center min-[1280px]:gap-8 min-[1280px]:px-6">
        <nav aria-label="Main" className="hidden items-center gap-7 whitespace-nowrap text-sm text-muted-ink min-[1280px]:flex">
          {NAV.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              // No prefetch for /graph: it loads the whole graph (about 4 MB), which
              // every page would otherwise download in the background.
              prefetch={item.href === "/graph" ? false : undefined}
              className="inline-flex min-h-6 items-center gap-1.5 transition-colors hover:text-ink"
            >
              <NavIcon href={item.href} />
              {item.label}
            </Link>
          ))}
        </nav>

        {/* gap-2: the icon buttons now carry their own 44 px click area (Dannaway p. 273). */}
        <div className="ml-auto flex items-center gap-2">
          <SearchPalette />

          <a
            href={METHOD_SOURCE_URL}
            target="_blank"
            rel="noopener noreferrer"
            aria-label="View the discourse-extraction methodology source (GitHub, opens in a new tab)"
            className="hidden h-11 w-11 sm:inline-flex items-center justify-center rounded-md text-muted-ink transition-colors hover:bg-secondary-surface hover:text-ink"
          >
            <GithubIcon className="h-4 w-4" />
          </a>

          <AuthStatus />
          <ThemeToggle />
          <MobileNav items={NAV} />
        </div>
        </div>
      </div>
    </header>
  );
}
