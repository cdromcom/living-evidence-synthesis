---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]"
  - "[[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]"
  - "[[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]"
  - "[[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in|EVD E-F11 · Accurate citations outnumbered errors in the sample]]"
  - "[[sysrev/dgraph/evidence/EVD - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed|EVD E-F13 · Annotators marked more evidence than context sentences]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22514-b6c5-7a86-af42-2829352c82c0
draftID: V-V3
title: "The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material."
summary: "Some evidence sources were excluded. The results do not cover citations that require checking a table, figure, or supplement."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "7"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

### Limitation

The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.

### Supporting Quote

> [!info] Quotes
>
> "We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common." (Sarol et al., 2024, p. 7, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 7
> **Caption:** The quote from Sarol et al., 2024, p. 7, Discussion, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
- [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]
- [[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in|EVD E-F11 · Accurate citations outnumbered errors in the sample]]
- [[sysrev/dgraph/evidence/EVD - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed|EVD E-F13 · Annotators marked more evidence than context sentences]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/ccf2be129ce6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/30a0dc43520e.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/2140b3b5c47e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/7472264289f4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/9df63cddb38a.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/9e3fa528f742.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
