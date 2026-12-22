---
author: Claude (Opus 4.7), [[Jay Patel]]
page_type: index/welcome
created: 2026-04-27
updated: 2026-11-29
generated_by: human-collaborated authoring; sections updated 2026-11-25 by Claude Sonnet 5.5
prompt_source: "[[2026-04-27-welcome-page]]"
vault: living-synthesis
human_verified: no
human_check_note: "Written and checked by JP in April 2026; the pipeline, node-type, layout, quality-signal and limitation sections were rewritten by Claude Sonnet 5.5 on 2026-11-25 and are waiting for JP's check."
---


> **Cloud sync warning (added 2026-12-05).** Keep the vault out of every cloud-sync process (iCloud Drive, OneDrive, Dropbox, Google Drive) or make the sync keep every file on disk. When a sync service is low on space it replaces files with empty stand-ins ("evicted" or "dataless" files). A script that reads one gets 0 bytes or a cut-off file, which broke git packs, PDFs and the selftest on 2026-12-03 to 2026-12-05. Best: put the vault in an unsynced folder (for example `~/lives`) and back it up with git. If it must stay in `~/Documents`: iCloud Drive, right-click the folder in Finder, choose Keep Downloaded (and turn off Optimize Mac Storage); OneDrive, choose Always Keep on This Device; Dropbox, choose Make available offline. Check with `ls -lO FILE` (the flag `dataless` means evicted) and read a file with Python to download it again. Keep Downloaded is a workaround: a service can still pause or fail, so check the count of `dataless` files before a long run.

# 👋 Welcome to the Living Synthesis vault

> [!info] One-line purpose
>
> **We have constructed a discourse graph of empirical evidence on automated technologies for research evaluation**built from peer-reviewed papers, organized so every claim is traceable to a paper passage and every screenshot grounds a verbatim quote.

---

## 🔭 Overarching research question

> [!question] In benchmarking experiments, how accurately, quickly, and cost-effectively can Large Language Models (LLMs), Pretrained Language Models (PLMs), other NLP models, fine-tuned systems, and AI agents evaluate scholarly abstracts, preprints, and full research reports, including journal articles, conference proceedings, and scholarly coursework, as well as research proposals and ethics-review materials?
>
> Source: Jay Patel & Joel Chan. Page: [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

> [!warning] The overarching research question MUST be provided by one or more human experts and then fine-tuned (refined) by them. The pipeline and the models never write or change it; they only use it to decide which questions, evidence and claims matter.

Every question that a paper asks (a QUE node) is a sub-question of this one: each QUE page links up to it, and the page lists them all, grouped by paper.

---

## 🎯 Purposes

This vault supports a **systematic review on the use of automated technologies (especially large language models) for research evaluation**: peer review, evidence appraisal, error detection, citation integrity, and reporting-quality assessment.

Instead of one long literature-review document, the vault decomposes findings into atomic, linkable units called **discourse graph nodes**. Each node grounds itself in a verbatim quote and a screenshot from the source PDF, so claims survive without you needing to re-read the underlying papers.

> [!tip] Analogy
>
> A Wikipedia-of-evidence where every assertion is backed by a clickable, screenshotted quote and where questions, claims, evidence, and limitations are connected as an interactive graph.

---

## 🧱 Six node types

| Icon | Type                 | Prefix | Role                                       |
| :--: | -------------------- | ------ | ------------------------------------------ |
|  ❓   | **Question**         | `QUE`  | Research questions the field is asking     |
|  💡  | **Claim**            | `CLM`  | Generalizations that papers argue for      |
|  🔬  | **Evidence**         | `EVD`  | Atomic empirical observations from a paper, in three tiers: primary (answers the research question), secondary (meta or contextual), tertiary |
|  ⚠️  | **Caveat**           | `CVT`  | Methodological limitations on evidence     |
|  📄  | **Source**           | `SRC`  | One paper: its summary, quality appraisal and reporting checks |

> [!example] How they connect
>
> ```
> ❓ QUE: Can LLMs identify errors in scientific papers?
>     ↳ 💡 CLM: Reasoning LLMs outperform non-reasoning models at error detection.
>         ↳ 🔬 EVD: OpenAI o3 achieved 48.2% hit rate on PDF inputs.
>             ↳ ⚠️ CVT: Only closed-source reasoning LLMs were evaluated.
> ```
>
> Claims can be *cross-paper*: a CLM lists every paper that makes it under "Key Papers Making This Claim". (EvidencePatterns were archived on 2026-11-25; see `pipeline/misc/archive/evd-patterns-2026-11-25/`.)

---

## 🗺️ How to navigate

> [!tip] Six ways in
>
> 🟦 **Top-down (recommended for first-time readers).** Open [[DGRAPH]]: a single nested index of every QUE → CLM → EVD → CVT path in the vault. Every node is a clickable wikilink.
>
> 🟪 **Filter-by-property.** Open [[ESS - Demo]]: a live database with 22 pre-built views for slicing the corpus by node type, 5C research dimension, methodological rigor, severity, or workflow status. Best when you want "show me only EVDs from low-external-validity-risk papers" or similar property filters.
>
> 🟩 **Question-first.** Browse the `questions/` folder. Each QUE file lists its supporting CLMs with EVDs nested underneath.
>
> 🟨 **Paper-first.** Browse `sysrev/dgraph/source/pdfs/` (the original papers, on your computer only) or `sysrev/dgraph/source/@<citekey>.md` (the bibliographic stub). EVDs from a paper are filename-tagged with `@<citekey>` so a folder grep finds them. The [[DGRAPH-TABLE]] shows a paper × node-type matrix for skimming.
>
> 🕸️ **Claim-first.** Browse `claims/`. A claim that several papers make lists all of them, with the supporting EVDs and the questions it answers.
>
> 🏆 **Leaderboard view.** Open [[Review-Arena]]: a head-to-head leaderboard of who wins at each subtask: AI alone, Human alone, or Human + AI. Each Subtask cell links back to its QUE for the full evidence base.

---

## 📁 File Locations

```
living-synthesis/
├── 👋  Welcome.md                 ← this file (its pipeline section is shown on the website's Data pipeline page)
├── sysrev/                        ← the evidence itself
│   ├── dgraph/
│   │   ├── questions/             ← QUE notes
│   │   ├── claims/                ← CLM notes
│   │   ├── evidence/              ← EVD notes + Attachments/ (all PNGs)
│   │   ├── caveats/               ← CVT notes
│   │   └── source/                ← one SRC note per paper + pdfs/ (the PDFs stay on your computer, not on GitHub)
│   ├── indexes/                   ← 🗺️ dgraph.md (start here), DGRAPH-TABLE.md, Review-Arena.md, ESS views
│   ├── picost/                    ← per-finding extraction records (JSON)
│   └── reference/
└── pipeline/                      ← how the evidence is made
    ├── skills/                    ← 🛠️ Skill.md (the steps), Skill-controls.md (run controls, drafting, checks), Skill-templates.md, Tools-and-Models.md, Quality-signals-spec.md, Review-sheets-spec.md, TIPS.md
    ├── scripts/                   ← reproducible scripts (see scripts/README.md)
    ├── templates/                 ← node templates (including the EVD tiers spec) and the quality-signal row names
    ├── screening/                 ← screening runs: which Zotero papers to ingest (reports and metadata-only data)
    ├── prompts/                   ← the prompts the pipeline sends to models (versioned files)
    ├── runs/                      ← one folder per run: call log, each model's unedited response, and for batch runs the manifest (stays local except design runs)
    ├── provenance/                ← AI-disclosure.md (GAMER checklist answers) and model-history.md
    ├── design/                    ← LIVES-design-spec.md (for the models that build the website)
    ├── logs/                      ← 📜 History.md (every change) and the early session log
    ├── misc/                      ← evd-validation/ (LOG.md, TODO.md, audits), prompt logs, backups
    ├── legal/  public/            ← permissions, and the static MkDocs render
```

---

## 🔍 What's inside a node

Open any EVD and you'll find:

> [!example] EVD node anatomy
>
> 🔗 **Source**: wikilink to the paper's SRC note.
>
> 📋 **Evidence**: the finding in plain words, the verbatim quote with its citation, and a grounding screenshot of the quote highlighted on the page. On the LIVES web app these are three tabs: Revised Quote, Original Quote, and Original Screenshot.
>
> 🧪 **Methods Context**: four subsections (What?, How?, When?, Who?) with the fields from the extraction card (for example Index test, Reference test, Timeframe, and Population).
>
> 📝 **Other Notes**: informal observations; on newer pages, the TRIPOD-LLM item 17 (Performance) table for this finding.
>
> ⚠️ **Caveats**: auto-derived list of CVTs that constrain this evidence.
>
> 💡 **Supports Claim(s)**: auto-derived list of CLMs from the same paper that this evidence may back.
>
> On the web app only the Evidence section starts open; the others open on a click. A grounding screenshot outside the Evidence section becomes a small camera button that opens the screenshot in the right sidebar, and the AI use note appears in the "About this node" line at the bottom of the page.


See this example EVD. Hover then click:
[[EVD - GPT-4 detected errors in 7 of 13 constructed papers|EVD - GPT-4 correctly detected errors in 7 of 13 constructed short CS papers]]


CLMs, CVTs, and QUEs follow analogous structures with their own reverse-link sections. See these examples:

[[CLM - LLM feedback is paper-specific not generic boilerplate|CLM - LLM-generated scientific feedback is paper-specific and not merely generic boilerplate]]

[[CVT - Only GPT-4 was tested as all other LLMs failed|CVT - Only GPT-4 was tested for error detection as all other LLMs failed entirely]]

[[QUE - Can LLMs verify author checklists in submissions|QUE - Can LLMs verify author-provided checklists in submitted papers?]]

---

## ✅ Why screenshots, not just quotes?

> [!info] Two grounding layers
>
> 1. **Verbatim quote**: text you can search, copy, and audit.
> 2. **Screenshot of the quote region**: visual proof that the quote came from the paper without re-reading the full PDF.
>
> Together they let a reader trust a node at a glance. The quote can be paste-checked; the screenshot rules out fabrication.

---

## 🧭 Quality signals to look for

> [!info] On every node
>
> - `NodeFormality: ReadyForInternal`: structurally complete; ready for human review and use.
> - `NodeFormality: draft`: not yet trusted: flagged by the verbatim audit, or waiting for human review. Today 24 of 211 nodes are drafts (14 EVDs, 6 CLMs, 4 CVTs). `pipeline/misc/evd-validation/paraphrase_report.tsv` lists the quotes that diverge from their paper.
> - **AI-use footer.** Every page written by the new pipeline ends with a collapsed footer that says which model and version made it, when, from which prompt (a link) and whether a person has checked it, following the GAMER checklist for reporting AI use. On the LIVES web app this footer is the "AI draft" link in the "About this node" line at the bottom of each page. Older pages get a footer that says what is known and what is not. The project-wide answers are in `pipeline/provenance/AI-disclosure.md`; who wrote what, by date, is in `pipeline/provenance/model-history.md`.
> - **Quality signal rows** (on each source page: validity, rigor, openness, reporting, and so on) use the names in `pipeline/templates/quality-signal-labels.json`, which is the one place a row is renamed. Two recent names: **Statistical Accuracy** (scripted checks on the paper's own numbers: percentages, GRIM and GRIMMER, sample sizes, confidence intervals, F1 and kappa, effect sizes and more) and **Hype/spin** (formerly Non-Significant Result Spin). Quality signals are produced by the optional Module Q, run only on request. On the LIVES web app the rows open with the Show Quality Signals button (key Q) on SRC and EVD pages; clicking a row opens its detail in the right sidebar, and the Quality signals, Quality appraisal, and TRIPOD-LLM reporting tables are shown in that sidebar, not in the article.

---

## 🏷️ Rigor tags on every EVD

Every EVD's frontmatter carries 8 inherited **paper-level rigor tags**. They summarize how methodologically robust the *paper* is (not the EVD specifically), so you can filter for "show me only EVDs from papers that pass the basics" before diving in. There are two families: **critical-appraisal** tags (does the design support the conclusions?) and **TRIPOD-LLM** tags (did the authors *report* what TRIPOD-LLM expects?). They answer different questions.

> [!info] Critical-appraisal tags (5 domains + 1 summary)
>
> One tag per domain telling you the risk-of-bias rating. Three buckets per domain:
>
> - 🟢 `low-risk` → defensibly rigorous on this dimension
> - 🟡 `some-concerns` → there are gaps, but not destructive
> - 🔴 `high-risk` → an obvious flaw that warrants caution
>
> The 5 domains:
>
> | Domain | What it asks |
> |---|---|
> | `appraisal/construct-validity/...` | Does the metric (F1, accuracy, kappa, etc.) actually measure what the authors claim, including the deployment construct, not just an academic proxy? |
> | `appraisal/internal-validity/...` | Could the comparison be biased? Test-set contamination, data leakage, confounded prompts, asymmetric scoring rules, LLM-as-judge circularity. |
> | `appraisal/external-validity/...` | Do findings generalize beyond this dataset / model / domain? Sample restrictions (single discipline, single conference, English-only) live here. |
> | `appraisal/statistical-rigor/...` | Confidence intervals, paired tests, multiple-comparison correction, sample size for the rare/important class. |
> | `appraisal/reproducibility/...` | Code + data availability, deterministic outputs (seed/temperature reported?), proprietary-API dependencies, dated model snapshots. |
>
> Plus one summary tag: `appraisal/overall/L<n>-M<n>-H<n>`: counts of low / some-concerns / high domains. Example: `appraisal/overall/L2-M2-H1` = 2 low-risk, 2 some-concerns, 1 high-risk across the 5 domains. Higher L number = more rigorous.

> [!info] TRIPOD-LLM tags (compliance bucket + raw proportion)
>
> [TRIPOD-LLM (Gallifant et al. 2024)](https://www.tripod-statement.org/tripod-llm/) is a reporting checklist (the vault's table lists 42 rows: items and sub-items) for studies that develop or evaluate LLMs. Each item gets one of four icons in the source page's TRIPOD-LLM table:
>
> - ✅ fully reported
> - · ⚠️ partially reported / unclear
> - · ❌ should be reported but missing
> - · ➖ not applicable
>
> The two TRIPOD-LLM tags condense those rows into a single proportion:
>
> - **`tripod-llm/compliance/<bucket>`**: bucketed reporting completeness.
> - Proportion = ✅ / (✅ + ⚠️ + ❌); ➖ rows are excluded as not applicable.
>   - `high` → ≥80% ✅ rate
>   - `moderate` → 60 to 80% ⚠️ rate
>   - `low` → <60% ❌ rate
> - **`tripod-llm/proportion/<NN>pct`**: the raw rounded percentage, useful for sorting (e.g., `tripod-llm/proportion/72pct`).
>
> **Important.** TRIPOD-LLM compliance and critical-appraisal rigor are *different things*. A paper can be ✅ across most TRIPOD-LLM items (it *says* a lot about its methods) yet still 🔴 on construct validity (the methods it describes don't actually support the deployment claim). Use both signals together. TRIPOD-LLM answers the question "did they tell us what we need to know?" and the appraisal answers the question "does what they did support what they conclude?"

> [!example] What this looks like in practice
>
> An EVD's frontmatter `tags:` block typically looks like:
>
> ```yaml
> tags:
>   - appraisal/construct-validity/some-concerns
>   - appraisal/internal-validity/low-risk
>   - appraisal/external-validity/high-risk
>   - appraisal/statistical-rigor/some-concerns
>   - appraisal/reproducibility/low-risk
>   - appraisal/overall/L2-M2-H1
>   - tripod-llm/compliance/moderate
>   - tripod-llm/proportion/73pct
> ```
>
> In Obsidian, click any tag to find every other EVD that shares it. Useful queries:
>
> - **Show me only EVDs from low-risk-on-external-validity papers** → click `appraisal/external-validity/low-risk`.
> - **Show me only EVDs from papers reporting transparently** → click `tripod-llm/compliance/high`.
> - **Find the most-rigorous-overall EVDs** → look for `appraisal/overall/L5-M0-H0` (none in this vault yet; most papers sit around L0-M3-H2).

> [!caution] Read before filtering
>
> The tags are **paper-level**, inherited by every EVD from the same paper. So all EVDs from a given paper share the same 8 tags. The tags don't tell you whether *this specific finding* is more or less rigorous than the paper average; they're a paper-level prior, not an EVD-level judgment. For per-EVD specifics, read the EVD's `## Other Notes` item-17 (Performance) mini-table and the source page's full Critical Appraisal section.

---

## ⚠️ Limitations and known gaps

> [!caution] Read before you cite
>
> - **Auto-derived links are paper-level overlaps, not statement-level entailments.** When `dgraph.md` or a node's reverse-link section says "EVDs from the cited papers", that is a paper-citekey match, not a guarantee that the EVD supports the claim.
> - **Not every quote is word-for-word.** A script compares quotes with the PDFs (`pipeline/misc/evd-validation/2026-11-24-signal-quote-audit.csv` for the quality tables; `paraphrase_report.tsv` for node quotes). On 2026-11-25, of 1,042 quoted quality-table rows, 579 matched a PDF with the right printed page, 221 matched with a PDF page number (fine when a paper prints none), 106 cited the wrong page, 72 were not found and 64 cited a PDF position on a PDF that prints page numbers, or no page; the audit flags roughly 110 EVD, CLM and CVT quotes as not verbatim.
> - **24 of 211 nodes are still `NodeFormality: draft`** (14 EVDs, 6 CLMs, 4 CVTs). Do not rely on them without checking the source PDF.
> - **Most pages predate the AI-use footer.** Pages from April to August 2026 were written mostly by Claude Sonnet 4.6, with some quote and quality-table re-curation by Claude Sonnet 5 on 2026-08-25. The model of some early batch agents was not recorded (see `pipeline/provenance/model-history.md`).
> - **Quality signals are AI-drafted and not yet human-verified.** The tables on the source pages have not been checked by a person row by row.
> - **Similar nodes are kept separate on purpose.** Caveats and questions that look alike often differ in a number, a model or a dataset; merging is only done after two models and a person agree (see the Skill).
> - **Methods Context anchors are paper-level for many EVDs.** Where several EVDs from the same paper share one methods quote, the anchor is approximate.
> - **The vault is scoped** to LLM-related research evaluation. Other domains' literature is not represented.

---

## 🛠️ The data pipeline: from PDFs to the LIVES web app

> [!info] Updated 2026-11-25 (pipeline v2)
> Papers go through the steps below in **batches of up to five** (`max_papers` in `pipeline/config/pipeline.json`), with human checks along the way. The steps are in `pipeline/skills/Skill.md` and the run controls, drafting, checks and optional modules in `pipeline/skills/Skill-controls.md`; models, prices and tools are in `pipeline/skills/Tools-and-Models.md`. Quality signals are a separate, optional stage (Module Q) that runs only when asked.

> [!info] Updated 2026-12-21 (models)
> Claude Opus 5.6 now extracts the findings from each PDF, GPT-6.2 Sol rechecks the flagged ones, and Gemini 4 Neon decides where the two disagree and settles disputed screenshots, so each check uses models from three developers (Anthropic, OpenAI, and Google) and no model checks its own work. Neon and Opus 5.6 rate the quality signals. Claude Sonnet 5.6 replaces Sonnet 5.5 for question tiers, link doubts, caption checks, and merge judgments (JP, 2026-12-21; `pipeline/config/models.json`). Opus 5.6 extraction has not been tested on a real paper yet.

> [!info] Updated 2026-11-30 (MVP flow, six stops for a person)
> The run now starts by **screening candidate papers** against seed papers (EmbeddingGemma 2, harrier-oss-v1-0.6b and DNA-VL-STEER-2B, majority vote; `screen_papers.py`), and JP chooses the papers. After the drafting stage: Sonnet 5.6 (high effort; Sonnet 5.5 before 2026-12-21) proposes the **question tiers** and a person confirms them (only **primary questions** and the evidence, claims and caveats that connect to them go on); the drafter writes a **one-line reason for every link between nodes** and Sonnet 5.6 flags doubtful links; a person reviews the **node names**; a **human expert reviews the links**, doubts first, in the sheet tab *Links (review)*; JP then **verifies the content of every kept node against the paper** (source crops, link reasons and a table and figure caption check beside each node) before the quality-signal run and before any SRC page is drafted. The other stops are the question merges (early) and JP's validation in the review sheets. Details: `pipeline/skills/Skill.md` (MVP scope, link review, content verification, screening, caption check) and the LIVES-DP Explorer.

```mermaid
flowchart TB
    subgraph IN["1. Ingest and read"]
        Z0["Screen candidate papers<br/>3 local embedding models, majority vote<br/>against seed papers; JP chooses"]
        A["Choose up to 5 papers<br/>PDFs, most recent version<br/>older versions go to the Archive folder"]
        B["Preflight check (PyMuPDF)<br/>born-digital or scanned? columns?<br/>tables as images? page labels"]
        C1["Read 1: Claude Opus 5.6<br/>PICOST findings in three tiers (primary, secondary, tertiary)<br/>with printed page numbers and verbatim spans"]
        C2["Read 2: PDF text layer<br/>PyMuPDF"]
        D{"Do the two reads<br/>agree?"}
        E["Page image decides:<br/>Claude Opus 5.6 first, then Sol<br/>re-reads; Gemini 4 Neon settles disagreements"]
    end

    subgraph EX["2. Extract (PICOST first)"]
        F["PICOST record per finding, saved as JSON<br/>every number has page, table, row, column<br/>Not reported if the paper does not say<br/>Results give EVDs, Discussion gives CVTs and CLMs,<br/>Introduction gives QUEs"]
        G["Spotlight: Opus 5.6 returns the exact quote,<br/>PyMuPDF finds it, boxes it and highlights the page<br/>a quote not found is a flag"]
        H["Checks: decision models (Liquid d1.2-ultra, Perplexity Decider 1.3)<br/>relevancy, fidelity, quote and table grounding<br/>every finding: Sol looks at the crop (pass, fail or cannot verify)<br/>Gemini 4 Neon only on rare disputes"]
        I["JP spot check A<br/>3 PICOST cards per paper<br/>an error stops the batch"]
    end

    subgraph WR["3. Write and crop"]
        J["Write the nodes from PICOST<br/>Sol drafts alone (no critique, vote or tiebreak),<br/>Neon checks node details and fixes low-score EVDs,<br/>a model never checks its own work<br/>nodes: EVD, QUE, CLM, CVT"]
        K["Crop screenshots<br/>PyMuPDF + pdftoppm<br/>whole quote, table or figure with caption<br/>pastel highlight by node type"]
        L{"Crop QA<br/>Sol checks every crop<br/>Gemini 4 Neon settles disputes"}
        M["Automatic audits<br/>quotes verbatim, numbers on the PICOST card,<br/>printed page map, links"]
    end

    subgraph FT["4. Fit into the graph"]
        T1["Question tiers: Sonnet 5.6 (high) proposes,<br/>a person confirms; only primary questions go on"]
        T2["Link review: one-line reason for every link,<br/>models flag doubts, a human expert reviews (doubts first)"]
        T3["Content verification: JP checks every kept node<br/>against the paper, with source crops and caption flags"]
        N1["EmbeddingGemma 2 (local)<br/>proposes matches to existing questions and claims<br/>and near-duplicates, same type only"]
        N2["GPT-6.2 Sol and Claude Sonnet 5.6<br/>judge each pair separately"]
        N3["A person verifies every merge or split<br/>subtle differences: do not merge"]
        N4["AI-use footer on every page<br/>model, version, time, prompt link, response<br/>GAMER checklist"]
    end

    subgraph RV["5. Review"]
        O1["Mirror Google Sheet<br/>vault_to_gsheet.py<br/>JP spot check B: crops and 2 numbers per EVD"]
        O2["Vault markdown in Obsidian updated<br/>only with JP's approval"]
    end

    subgraph PB["6. Publish"]
        P["Pull request to the GitHub repo<br/>reviewed, then merged"]
        Q["Build graph data<br/>scripts/build-graph.mjs<br/>graph-data.generated.json, node IDs kept"]
        R["Vercel deploys<br/>the LIVES web app"]
        S["Readers and reviewers<br/>reviews under galaxy names<br/>stored in Supabase"]
    end

    MQ["Module Q, automatic after every batch<br/>quality signal tables, Statistical Accuracy scripts,<br/>provenance scripts, decision-model check of quotes"]

    Z0 --> A
    A --> B
    B --> C1
    B --> C2
    C1 --> D
    C2 --> D
    D -->|"yes"| F
    D -->|"no"| E
    E --> F
    F --> G
    G --> H
    H --> I
    I -->|"pass"| J
    I -.->|"error: fix the prompt, rerun"| C1
    J --> K
    K --> L
    L -->|"pass"| M
    L -.->|"fail: re-crop up to 2 times, then flag"| K
    M --> T1
    T1 --> T2
    T2 --> T3
    T3 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> O1
    O1 --> O2
    O2 --> P
    P --> Q
    Q --> R
    R --> S
    S -.->|"reviews flag errors"| O1
    M -.-> MQ
    MQ -.-> O1

    classDef model fill:#E3F2FD,stroke:#1565C0,color:#0D47A1;
    classDef tool fill:#F1F8E9,stroke:#2E7D32,color:#1B5E20;
    classDef human fill:#FFF8E1,stroke:#F57F17,color:#5D4037;
    classDef out fill:#FCE4EC,stroke:#AD1457,color:#880E4F;
    class C1,E,J,H,N2,T1 model;
    class B,C2,G,K,M,N1,N4,Q,Z0 tool;
    class A,I,N3,O1,O2,P,T2,T3 human;
    class F,R,S,MQ out;
```

**Legend.** Blue boxes are model steps (Claude Opus 5.6 for extraction and as the second quality-signal rater, GPT-6.2 Sol, Gemini 4 Neon for settling disagreements and node checks, Claude Sonnet 5.6 for question tiers, link doubts, caption checks, and merge judgments, the decision models). Green boxes are tools and scripts (PyMuPDF, `pdftoppm`, EmbeddingGemma 2, the audit and build scripts). Yellow boxes are human or approval steps. Pink boxes are outputs and the optional quality stage. Dotted arrows are loops or optional paths.

| Step | Model or tool | Output | Human check |
|---|---|---|---|
| Preflight | PyMuPDF | PDF health report | none |
| Read | Claude Opus 5.6 + PDF text layer | page-by-page text and tables | Sol re-read; Gemini 4 Neon settles disagreements |
| Extract | Claude Opus 5.6 (Gemini 4 Neon before 2026-12-21); Sol re-reads low-confidence and multi-page items | PICOST JSON with locators, bounding boxes and highlighted spans | spot check A |
| Check | decision models (relevancy, fidelity, quote and table grounding); Sol and Gemini 4 Neon on flagged records | pass or flag per record | threshold set in the pilot |
| Write | Sol (Medium) drafts every node alone (EVD, QUE, CLM, CVT); Neon (Medium) checks node details and fixes EVDs with low decision-model scores | vault markdown nodes | none until review |
| Crop | PyMuPDF, `pdftoppm`; Sol QA, Gemini 4 Neon on disputes | verified screenshots | spot check B |
| Audit | scripts (`verbatim_audit.py`, `check_links.py`, `pdf_pages.py`) | verbatim, numbers, page and link checks | none |
| Screen (before step 1) | EmbeddingGemma 2, harrier-oss-v1-0.6b, DNA-VL-STEER-2B (local, majority vote) | ranked candidates in a sheet (include, maybe, exclude) with an Analysis tab | JP chooses the papers |
| Question tiers | Sonnet 5.6 (high effort) | a tier and a reason per question | a person confirms; only primary questions go on |
| Link review | Sol writes a reason per link; Sonnet 5.6 (high) flags doubts | tab Links (review) | a human expert reviews the links, doubts first; corrections are applied |
| Content verification | scripts; 3 embedding models and Sonnet 5.6 (medium) check table and figure captions | a page with each kept node beside its source crops | JP verifies every kept node against the paper |
| Fit into the graph | EmbeddingGemma 2, GPT-6.2 Sol, Sonnet 5.6 | proposed links, merges and splits with reasons, all logged | a person verifies every merge or split |
| Footer | `call_logger.py` | AI-use footer from the call log | none |
| Review | `vault_to_gsheet.py` | the mirror Google Sheet | JP judges accuracy there |
| Publish | GitHub PR, `build-graph.mjs`, Vercel | the live LIVES web app | JP approves merges |
| Quality signals (optional) | Neon and Opus 5.6 rate every row (both medium effort); Sol (medium) adjudicates rows where they differ; decision models and scripts check; all ratings logged to a benchmark sheet | TRIPOD-LLM and appraisal tables, Statistical Accuracy findings | JP reviews the sheet |

---

## 🔁 How to add a new paper

> [!warning] For vault maintainers, not readers
> This section is for someone *extending* the vault, not for someone *browsing* it. If you are here to read evidence, jump back to **[How to navigate](#how-to-navigate)**.

1. **Put the PDF in** `sysrev/dgraph/source/pdfs/` (the PDFs stay on your computer; they are not on GitHub). Use the most recent version of a paper; move older versions to the Archive folder. Put its supplementary materials and appendices there too, named `<paper file name> - supplement 1.pdf`; the Skill asks whether they are present and searches for missing ones if you say no.
2. **Run the pipeline in `pipeline/skills/Skill.md`** (Setup, Inputs, Steps 1 to 10). For up to four PDFs at a time (`limits.max_papers` in `config/pipeline.json`) run `python3 pipeline/scripts/lives_run.py <pdfs> --question "<research question>" --mode standard|batch`: Claude Opus 5.6 extracts findings in three tiers (primary answers the question, secondary is meta or contextual, tertiary is other context), PyMuPDF checks every quote, GPT-6.2 Sol rechecks flagged findings and Gemini 4 Neon adjudicates disagreements, and the batch stops under the `cap_usd` in `config/pipeline.json` with a run manifest. Then build the review sheet with `run_to_gsheet.py` and review it. Nodes are then drafted by Sol alone, crops are checked, and the audits run.
3. **Fit the new nodes into the graph** (Skill section "Matching, linking, merging and splitting"): EmbeddingGemma 2 proposes, GPT-6.2 Sol and Claude Sonnet 5.6 judge, a person verifies every merge or split. Then run `python3 pipeline/scripts/check_links.py` and `python3 pipeline/scripts/reverse_links.py`.
4. **Add the AI-use footer** to every page written or changed (Skill Step 4c); log every model call with `pipeline/scripts/call_logger.py`, and commit each prompt in `pipeline/prompts/` before using it.
5. **Quality signals run after every batch:** Module Q (67 rows rated by Neon and Opus 5.6 at medium effort, Sol adjudicating differences, each rating verified against its quote; provenance, links, code and data repositories and statistics checked by scripts; results in the review sheet and in the side panel of the web app). Pangram only on JP's command.
6. **Record what you did:** add an entry at the top of `pipeline/logs/History.md` and, for a working session, a section in `pipeline/misc/evd-validation/LOG.md`; save the prompts to `pipeline/misc/prompts/`.
7. **Cross-paper synthesis** (Review-Arena, MkDocs render, ESS Bases; EvidencePatterns are retired) follows in `pipeline/skills/Skill-synthesis.md`, after a batch. Do **not** auto-fill Review-Arena cells: cell-level synthesis is reserved for humans (governance decision of 2026-05-04, in `History.md`).
8. **Publish:** run `python3 pipeline/scripts/check_repo_sync.py` against a checkout of the GitHub repository, copy the vault into the repository's `vault/` folder, open a pull request, and merge it after review. The website rebuilds from `vault/`.

---

## 💰 What a batch costs: time, money and human attention (measured 2026-12-06)

> [!info] Source and status
> Measured on the first full batch set (`overnight-2026-12-06`): 7 runs, 29 open-data papers, run on 2026-12-05 and 2026-12-06. Times come from each run's `manifest.json` stage log, costs from the manifests and from `calls.jsonl` (estimates, not provider invoices). Written by Claude Sonnet 5.5 from those logs; JP has not checked this section.

**Money per paper (USD)**

| Part of the pipeline | Per paper | This batch (29 papers) | Notes |
| --- | --- | --- | --- |
| Extraction through verification (manifest `spent_usd`) | $2.54 on average (runs ranged $2.01 to $3.21) | $73.69 | PIRD extraction, quote checks, drafts, quality signals with two raters, content verification checks |
| SRC page and node pages | about $0.24 | $7.01 (per-call recorded cost, batch rate) | OpenAI writer $2.38, Google judge $2.06, Anthropic $2.57 |
| Pangram AI-writing check (optional) | $3.11 on average at the bulk rate over the 9 papers checked; the longest, Tu 2026 (19,387 words), cost $7.76 | $33.01 for 9 papers | $0.04 per 100 words on the bulk route; priced per word, so long papers cost most |
| **Total for papers that got every step** | **about $6 per paper with Pangram, $3 without** | **$113.71 for what was run** | The 18 papers without a Pangram result are not in the total |

Money that was spent without adding to the result: $5.05 more than needed on 8 Pangram checks sent on the standard route (bulk is 20% cheaper), and $2.95 on a run that was stopped and replaced (`2026-12-05_o5-h1c-h2a`). Screening, search and the 2026-11-28 pilot are not in these numbers.

**Elapsed time** (stage times are from the manifests of runs `o5b-h2a` (4 papers) and `o6-h2b` (5 papers) only; the other five runs were not compared)

| Stage | Time measured | Notes |
| --- | --- | --- |
| Extraction batch per run | 10 to 15 minutes | 2 to 5 papers per run |
| Quote check, recheck, adjudication | 6 to 11 minutes per run | |
| Drafting and draft checks | 28 to 39 minutes per run | |
| Quality signals (two raters and adjudicator) | 15 to 24 minutes per run | |
| Content verification checks | 5 to 6 minutes per run | |
| SRC pages | 21 to 22 minutes per run when it ran without a failure | Model batches; most of the time is waiting |
| Node pages | about 1.5 minutes per paper, run one paper after another | 29 papers took about 45 minutes |
| Pangram | about 0.9 seconds per 1,000 words | The whole `qs_export --checks-only` step took about 7 minutes for 5 runs, mostly provenance link checks |

The first run started at 23:40 on 2026-12-05 and the last node page was written at 17:05 on 2026-12-06, which is 17 hours 25 minutes on the clock. Most of that time was the pipeline waiting for JP at the human check stops listed below, not computing.

**Human attention (measured in stops, not hours)**

JP's hours were **not** logged for this batch, so we cannot give a figure. What the pipeline asks for, per batch set:
- reading and approving the node names, question merges, link stances and content verification sheet (one sheet per run, content verification approved by JP on 2026-12-06),
- spot-checking rows in the quality-signal workbooks (JP checked the o1a-e3 workbook and read back all 18 rewritten AI-writing rows),
- reporting the balance of each API account before a batch, and accepting or changing the Pangram plan,
- checking the finished pages (the node and SRC pages carry "test, not validated" until a person has read them).

The pipeline sounds an alarm at each stop. Plan to be reachable at those times; the pipeline waits and spends nothing while it waits.

**Lessons about investment**
- **Fund every account before a batch set.** On 2026-12-06 the Anthropic balance ran out while 7 SRC runs were running. 3 of the 7 stopped (`o2-e4a`, `o4-h1b`, `o6-h2b`), and the node-page script failed once with the same error. After a top-up of $39.71 the three runs were started again and reused their saved answers, so the repeat cost little. Check Anthropic, OpenAI, Google and Pangram balances first. Google's usage can take hours to appear on a personal account, so keep a margin.
- **Plan Pangram first.** `pangram_plan.py --balance USD` prints the papers, predicted cost and time for your balance before any word is sent. The bulk route is always used.
- **Budget about $3 per paper, plus Pangram.** For 29 papers that is about $88 without Pangram, and about $120 for what this batch ran (9 of 29 papers checked with Pangram).
- **Not yet measured:** JP's hours per batch, the cost of re-checking pages by hand, plagiarism checks (still to do by hand for 19 papers), and the energy or attention cost of waiting for stops overnight.

---

## 📚 Further reading

- **[[dgraph]]**: the comprehensive nested index.
- **[[History]]**: every change made to the vault, newest first.
- **[[Skill]]**: the skill for extracting nodes from new papers.
- **[[Tools-and-Models]]**: the PDF tools and AI models, token budgets, prices, and the statistical-check and embedding tools (for maintainers).
- **[[Pipeline-design-and-longevity]]**: how the pipeline is built to last, and how to swap models or customize it for another review.
- **[[TIPS]]**: short practical lessons (Google Cloud billing, Zotero).
- **[[Review-sheets-spec]]**: the step-by-step review sheets and the quality-signals benchmark sheet.
- **[[T - EVD tiers]]**: primary, secondary and tertiary evidence.
- **[[AI-disclosure]]** and **[[model-history]]**: how AI was used here (GAMER checklist) and which model wrote what, by date.
- **[[LOG]]**: the working log of the benchmarking and pipeline-v2 sessions, with the prompt log beside it.
- **[[LIVES-design-spec]]**: the design and development spec for the website.

---

> [!info] Generated metadata
>
> The properties at the top of this file (`author`, `page_type`, `created`, `updated`, `generated_by`, `prompt_source`) follow the convention from SKILL.md Step 10. Every generated document carries provenance back to the prompt that asked for it.

## 2026-11-27: what changed

**Lean model plan (JP, 2026-11-27; pending validation, not built).** Target at most $2.49 per paper for extraction, quality signals, TRIPOD-LLM and the quality appraisal table. Quality signals and TRIPOD-LLM rows: Gemini 4 Neon (high) rates every row; low-confidence rows go to GPT-6.2 Sol (high); if Sol is also unsure the row goes to JP; Opus 5.5 is not used. Verification: when the two decision models disagree, Neon (medium) judges instead of Sonnet 5.5. Quote reading from screenshots: Neon replaces Sonnet. Drafting: first drafts by GPT-6.2 Sol only, critique by Neon only, tiebreaker Sonnet 5.5. EVD rework below 0.60: Sol (medium). Classifying sampled problems: a small local model to try (Neon low as the hosted fallback). Grouping questions, claims, evidence and caveats: EmbeddingGemma 2 (local) finds candidates, Neon (medium) decides. The estimate from pilot logs is about $3.0 to $3.5, above the target (see `misc/evd-validation/TODO.md`). This plan is superseded by the procedure in `config/models.json` (see the 2026-11-28 note below); the three-rater setting is now only the optional `max_accuracy` mode.

**Long-term aim (JP, 2026-11-27): a fully local and open LIVES-DP** within 6 to 12 months, for user control, fine-tuning, privacy, security and reliability, and so that a review of 100 or more papers does not cost hundreds of dollars. Needed: one multimodal (text and image, English) model that is fairly capable and runs in 24 to 128 GB of RAM. Candidates to benchmark on the pilot papers (from a web search on 2026-11-27, not tested here): Qwen3-VL in the 8B to 32B sizes (quantized) and InternVL3 (MIT license); Gemma 3 is the older option. Steps already local: PyMuPDF, python-docx, MinerU, Marker, EmbeddingGemma 2.

**LIVES-DP Explorer (2026-11-27).** An interactive page (30 steps in 7 phases; tool type, cost per paper, time and the evidence behind each accuracy figure) is at https://claude.ai/artifact/L5EBs2wZX1fiRkXUJH7WnA (private; source `pipeline/docs/lives-dp-explorer.html`). No step is scored against JP's labels yet.

**Superseded in part on 2026-11-28 (JP): quality-signal and TRIPOD rows now have two raters, Neon and Opus 5.5 (both medium), and Sol (medium) adjudicates rows where they differ; Opus 5.5 is used only as that second rater. The paragraph below is otherwise current; where it says the Opus role is gone or that Neon alone rates, read this note instead.**

**Model procedure now in config (JP, 2026-11-27, later; supersedes the lean plan above where they differ; still pending validation by JP's labels).** Extraction Neon; second reading Sol; settling disagreements Sonnet 5.5; the Opus 5.5 role is gone (no role uses it; vision disputes go to Sonnet 5.5). Quality-signal and TRIPOD rows: Neon (high) rates, a low-confidence row goes to Sol (high), and if Sol is also unsure the row is marked needs_human. Drafting: Sol drafts alone (no critique, no vote, no tiebreak); Neon (medium) runs the node-detail check; EVD rework by Neon (medium) fixes errors only and lists each change. Verification: Perplexity Decider 1.3, Liquid d1.2-ultra (d1.3-ultra when available) and bison-1 (shadow) score every item; the judge is never the model that produced the item (Sol judges Neon's items and Neon's ratings; Neon judges Sol's fallback ratings); quote screenshots are read by Sol (low), not by the extractor. Items are flagged for human examination when the judge scores below 0.75, when a decision model scores below 0.5 and the judge does not pass it, or when the judge and the decision-model majority disagree. Grouping: EmbeddingGemma 2 plus Neon (medium). Sorting of sampled revisions to note: Neon (low), on request only. The local Gemma 4 12B QAT test was dropped: on the 24 GB laptop it needed 435 and 508 seconds for two items (2,500 tokens each, about 5 tokens per second) and slowed the machine. Inkling 2 Mini is 16.1 GB at 4-bit (MLX) and was not tried. Estimated cost per paper with these roles, from old token logs, batch prices: $2.32 pooled over four papers (range 1.79 to 2.98); about $2.91 when the stages configured as standard mode are priced at list price. Target: at most $2.49.
