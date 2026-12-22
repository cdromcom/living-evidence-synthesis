// The data pipeline as data, for the /pipeline page (design review follow-up, JP, 2026-12-20).
// Source of truth: the "🛠️ The data pipeline" section of vault/Welcome.md and
// vault/pipeline/skills/Skill.md. When the pipeline changes, update this file in the same PR.
// Models updated 2026-12-21 (JP): Sonnet 5.6 and Opus 5.6 screen; Opus 5.6 extracts and rates; Neon adjudicates; Sonnet 5.6 in the Sonnet roles.

export type StepKind = "model" | "tool" | "person";

export type PipelineStep = {
  kind: StepKind;
  title: string;
  detail: string;
  /** Models, scripts or people named in the step. */
  by: string[];
};

export type PipelineStage = {
  n: number;
  name: string;
  /** One line: what comes out of the stage. */
  output: string;
  steps: PipelineStep[];
  /** A loop back, shown under the steps. */
  loop?: string;
};

export const PIPELINE_FACTS = [
  { value: "Up to 5", label: "papers per batch" },
  { value: "6", label: "stages" },
  { value: "6", label: "stops for a person" },
] as const;

export const PIPELINE_STAGES: PipelineStage[] = [
  {
    n: 1,
    name: "Ingest and read",
    output: "Each paper read twice, page by page",
    steps: [
      { kind: "model", title: "Screen candidates", detail: "One model rates each title and abstract with the approved PIRD-OT prompt and sets the decision; a second model gives an advisory second opinion on every include and maybe; a decision model rates every record and decides any record the first gives no answer for.", by: ["Sonnet 5.6", "Opus 5.6", "Perplexity Decider 1.3"] },
      { kind: "person", title: "Choose the papers", detail: "Up to five PDFs, most recent version; older versions go to the archive.", by: ["JP"] },
      { kind: "tool", title: "Preflight", detail: "Born-digital or scanned, columns, tables as images, printed page labels.", by: ["PyMuPDF"] },
      { kind: "model", title: "Two independent reads", detail: "A model reads the PDF; the text layer is read separately. Where they disagree, the page image decides.", by: ["Opus 5.6", "PDF text layer", "Sol", "Gemini 4 Neon"] },
    ],
  },
  {
    n: 2,
    name: "Extract",
    output: "A PICOST record per finding, every number located",
    steps: [
      { kind: "model", title: "PICOST records", detail: "Page, table, row and column for every number; \"Not reported\" when the paper is silent.", by: ["Opus 5.6"] },
      { kind: "tool", title: "Spotlight the quote", detail: "The exact quote is found and highlighted on the page; a quote not found is a flag.", by: ["PyMuPDF"] },
      { kind: "model", title: "Check every finding", detail: "Relevancy, fidelity, quote and table grounding, and a look at each crop.", by: ["Decision models", "Sol", "Gemini 4 Neon"] },
      { kind: "person", title: "Spot check A", detail: "Three PICOST cards per paper; one error stops the batch.", by: ["JP"] },
      { kind: "model", title: "Prompting tactics", detail: "Two models code 11 prompting tactics, each backed by a quote; a third settles disagreements. Three papers per batch are spot-checked.", by: ["Gemini 4 Neon", "Opus 5.6", "Sol", "prompt_tactics.py", "JP"] },
    ],
    loop: "An error in spot check A means the prompt is fixed and the batch reruns.",
  },
  {
    n: 3,
    name: "Write and crop",
    output: "Draft EVD, QUE, CLM and CVT nodes with verified crops",
    steps: [
      { kind: "model", title: "Draft the nodes", detail: "One model drafts; another checks details. A model never checks its own work.", by: ["Sol", "Gemini 4 Neon"] },
      { kind: "person", title: "Group long lists", detail: "A model proposes two to six subtype headings for each list of six or more linked nodes; a person approves them before they are applied. Nothing is reworded or dropped.", by: ["Opus 5.6", "group_lists.py", "JP"] },
      { kind: "tool", title: "Crop the source", detail: "The whole quote, table or figure with its caption, highlighted by node type.", by: ["PyMuPDF", "pdftoppm"] },
      { kind: "model", title: "Crop QA", detail: "Every crop is checked; a failed crop is redone up to twice, then flagged.", by: ["Sol", "Gemini 4 Neon"] },
      { kind: "tool", title: "Automatic audits", detail: "Quotes verbatim, numbers on the PICOST card, printed page map, links.", by: ["verbatim_audit.py", "check_links.py", "pdf_pages.py"] },
    ],
  },
  {
    n: 4,
    name: "Fit into the graph",
    output: "Nodes linked, merged or kept apart, with reasons",
    steps: [
      { kind: "person", title: "Question tiers", detail: "A model proposes tiers; a person confirms. Only primary questions go on.", by: ["Sonnet 5.6", "Person"] },
      { kind: "person", title: "Link review", detail: "Every link has a one-line reason; a human expert reviews the doubtful ones first.", by: ["Sol", "Sonnet 5.6", "Opus 5.6", "Expert"] },
      { kind: "person", title: "Content verification", detail: "Every kept node is checked against the paper, beside its source crops.", by: ["JP"] },
      { kind: "person", title: "Merges and splits", detail: "Models propose and judge near-duplicates; a person verifies each one.", by: ["EmbeddingGemma 2", "Sol", "Sonnet 5.6", "Person"] },
    ],
  },
  {
    n: 5,
    name: "Review",
    output: "A mirror sheet, and the vault updated on approval",
    steps: [
      { kind: "tool", title: "AI-use footer", detail: "Model, version, time, prompt and response on every page.", by: ["call_logger.py"] },
      { kind: "person", title: "Spot check B", detail: "Crops and two numbers per evidence node, in the mirror Google Sheet.", by: ["vault_to_gsheet.py", "JP"] },
      { kind: "person", title: "Vault update", detail: "The Obsidian vault changes only with JP's approval.", by: ["JP"] },
    ],
  },
  {
    n: 6,
    name: "Publish",
    output: "The live LIVES web app",
    steps: [
      { kind: "person", title: "Pull request", detail: "Reviewed, then merged.", by: ["GitHub", "JP"] },
      { kind: "tool", title: "Build the graph", detail: "Node IDs stay the same from build to build.", by: ["build-graph.mjs"] },
      { kind: "tool", title: "Deploy", detail: "Vercel publishes the site.", by: ["Vercel"] },
      { kind: "person", title: "Readers review", detail: "Signed-in reviewers leave verdicts that feed the next review.", by: ["Supabase"] },
    ],
    loop: "Reviews that flag an error go back to the mirror sheet in stage 5.",
  },
];

export const QUALITY_MODULE = {
  name: "Module Q: quality signals",
  detail: "After each batch: two models rate every appraisal and TRIPOD-LLM row, a third settles differences, and scripts check statistics and provenance.",
  by: ["Gemini 4 Neon", "Opus 5.6", "Sol", "Scripts"],
};
