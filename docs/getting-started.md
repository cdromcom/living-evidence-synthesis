[Overview](../README.md) | [Architecture](architecture.md) | **Getting started** | [Rendering and prompts](rendering-and-prompts.md) | [Review and build](review-and-build.md) | [Source pages](source-pages.md)

---

# Getting started

### Open the vault in Obsidian

`vault/` is the full Obsidian vault behind this site, so you can browse and
extend the discourse graph directly:

1. Clone the repo: `git clone https://github.com/cdromcom/living-evidence-synthesis.git`
2. In Obsidian, choose **Open folder as vault** and select the `vault/` folder.
3. Node templates are in `vault/pipeline/templates/`; the `.base` file (`vault/sysrev/indexes/ESS.base`) is a saved table view of the nodes.
4. Every node carries a `human_reviewed` field (`yes`/`no`) in its frontmatter,
   so you can tell AI-drafted nodes from human-checked ones.

The vault has two parent folders: `vault/sysrev/` contains the systematic-review content
(the discourse-graph nodes under `dgraph/`: questions, claims, evidence, caveats, and source,
whose `src-attachments/` folder has the screenshot crops; plus indexes, picost, pirdot, and
reference) and `vault/pipeline/` contains the meta content about how the review is built and
published (skills, templates, scripts, logs, legal, misc). The vault root also has
`Welcome.md`, the working logs `Log.md` and `LOG-batch03.md`, `TODO-JP.md`, and a `source/`
folder with one older SRC file.

Curation scripts and audit reports are in `vault/pipeline/scripts/` and `vault/pipeline/misc/`.
The screening data for the underlying systematic review is in `data/` (see
[`data/README.md`](../data/README.md)).

### Run the site

```bash
nvm use          # or: check .nvmrc; this project is pinned to Node 22
npm install
npm run dev       # http://localhost:3000
```

`npm run build` produces the production build; `npm run start` serves it.

Data comes from `scripts/build-graph.mjs`, which parses the vault committed
at `vault/` into `lib/graph-data.generated.json`. Re-run it
(`node scripts/build-graph.mjs`) after editing the vault, and commit both
the vault change and the regenerated JSON together.

Note: `vault/sysrev/dgraph/source/pdfs/` (the full source paper PDFs) is deliberately
excluded from this repo; publishing entire copyrighted articles publicly
isn't something this project does. The embedded screenshot crops of
individual tables and figures inside node markdown files are committed, under
`vault/` (mostly `vault/sysrev/dgraph/source/src-attachments/`). Next only serves `public/`, so
`scripts/sync-attachments.mjs` (run from `preflight`, i.e. before both `dev`
and `build`) copies the referenced crops into `public/vault-img/`, which is
gitignored; the originals stay in the vault and the repo does not carry two
copies. It also prints any embed whose file is missing.

### Design guides

- [`docs/design/look-and-feel.md`](design/look-and-feel.md) is the guide to
  reproduce the site's look, feel, and UX.
- [`docs/design/readability-rules-2026-12-13.md`](design/readability-rules-2026-12-13.md)
  lists the readability and hierarchy rules behind the type scale, each with
  its source and page.
- [Architecture](architecture.md) summarises the pages and the look;
  [Rendering and prompts](rendering-and-prompts.md) and
  [Source pages](source-pages.md) describe the node pages.
