import type { Metadata } from "next";
import "./globals.css";
// Math is rendered to KaTeX markup at build time (lib/markdown.ts); this is the
// stylesheet that markup needs. No KaTeX JavaScript ships to the browser.
import "katex/dist/katex.min.css";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import HelpLauncher from "@/components/HelpLauncher";
import { SITE_URL } from "@/lib/site";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: "LIVES | Living Evidence Synthesis of AI in scholarly evaluation",
  description:
    "A discourse-graph explorer synthesizing evidence on whether LLMs can be used for peer review and evidence appraisal of scientific literature.",
};

const NO_FLASH_THEME_SCRIPT = `
(function () {
  try {
    var stored = localStorage.getItem("theme");
    var theme = stored || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    document.documentElement.setAttribute("data-theme", theme);
    if (localStorage.getItem("links") === "underline") document.documentElement.setAttribute("data-links", "underline");
  } catch (e) {}
})();
`;

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className="h-full" suppressHydrationWarning>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap"
        />
        {/* Set data-theme before first paint to avoid a light/dark flash. */}
        <script dangerouslySetInnerHTML={{ __html: NO_FLASH_THEME_SCRIPT }} />
      </head>
      <body className="min-h-full flex flex-col bg-paper text-ink font-body antialiased">
        <a
          href="#main-content"
          className="sr-only z-[100] rounded-md bg-forest px-4 py-2 text-sm font-medium text-paper focus:not-sr-only focus:fixed focus:left-4 focus:top-4"
        >
          Skip to main content
        </a>
        <Header />
        <div className="flex-1">{children}</div>
        <Footer />
        <HelpLauncher />
      </body>
    </html>
  );
}
