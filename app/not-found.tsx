import Link from "next/link";

export const metadata = { title: "Page not found | Living Evidence Synthesis" };

/**
 * The 404 page (design review fix 1, 2026-12-20): a search box and the main ways back in,
 * so a dead link is not a dead end. Retired node IDs have their own page and never land here.
 */
export default function NotFound() {
  return (
    <main id="main-content" tabIndex={-1} className="mx-auto max-w-2xl px-4 py-16 sm:px-6">
      <p className="mono text-sm text-muted-ink">404</p>
      <h1 className="type-title mt-2 font-semibold">This page isn’t here</h1>
      <p className="mt-3 text-muted-ink">
        The link may be old, or the address may have a typo. Search the nodes, or go back in through the graph or the list.
      </p>
      <form action="/nodes" method="get" role="search" className="mt-8 flex max-w-lg gap-2">
        <label htmlFor="nf-q" className="sr-only">
          Search nodes
        </label>
        <input
          id="nf-q"
          name="q"
          type="search"
          placeholder="Search questions, claims, evidence…"
          className="min-h-11 flex-1 rounded-full border border-border bg-card px-4 text-base text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
        />
        <button type="submit" className="min-h-11 rounded-full bg-forest-fill px-5 text-sm font-semibold text-white">
          Search
        </button>
      </form>
      <nav className="mt-8 flex flex-wrap gap-3" aria-label="Ways back in">
        <Link href="/graph" prefetch={false} className="btn-quiet">Graph</Link>
        <Link href="/nodes" className="btn-quiet">List of nodes</Link>
        <Link href="/about" className="btn-quiet">About</Link>
        <Link href="/" className="btn-quiet">Home</Link>
      </nav>
    </main>
  );
}
