---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]"
  - "[[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]"
  - "[[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]"
  - "[[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations better with gold evidence than top-20 retrieval, and improved with added gold|EVD E-F8 · Human-selected evidence improved classification more than context]]"
  - "[[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical|EVD E-F10 · Annotators agreed more on context than accuracy]]"
  - "[[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in|EVD E-F11 · Accurate citations outnumbered errors in the sample]]"
  - "[[sysrev/dgraph/evidence/EVD - Human raters classified major and minor errors across 3063 PubMed Central Open Access biomedical citations (major 92|EVD E-F12 · Ambiguous citation style was the most common error]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22514-b553-7582-90fa-ce81d655056c
draftID: V-V1
title: "Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate."
summary: "Limited agreement on the benchmark. Annotators lacked topic-specific expertise and reached only fair agreement on evidence selection and citation accuracy."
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

Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.

### Supporting Quote

> [!info] Quotes
>
> "Our annotation yielded fair inter-annotator agreement for evidence sentence annotation and citation accuracy classification. Hiring annotators with specific expertise in the topic areas of the reference papers could have improved agreement, but was not feasible." (Sarol et al., 2024, p. 7, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 7
> **Caption:** The quote from Sarol et al., 2024, p. 7, Discussion, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
- [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations better with gold evidence than top-20 retrieval, and improved with added gold|EVD E-F8 · Human-selected evidence improved classification more than context]]
- [[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical|EVD E-F10 · Annotators agreed more on context than accuracy]]
- [[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in|EVD E-F11 · Accurate citations outnumbered errors in the sample]]
- [[sysrev/dgraph/evidence/EVD - Human raters classified major and minor errors across 3063 PubMed Central Open Access biomedical citations (major 92|EVD E-F12 · Ambiguous citation style was the most common error]]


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
