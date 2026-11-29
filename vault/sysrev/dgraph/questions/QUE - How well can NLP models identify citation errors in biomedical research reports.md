---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can NLP models identify citation errors in biomedical research reports?"
  - "QUE - How well can NLP models screen research reports for citation errors?"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22514-b0d7-7e53-a001-a9e742d18e9b
draftID: Q-Q1
title: "How well can NLP models identify citation errors in biomedical research reports?"
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "1"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We construct a corpus and propose natural language processing (NLP) methods to identify such errors in biomedical publications." (Sarol et al., 2024, p. 1, Abstract)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 1
> **Caption:** The quote from Sarol et al., 2024, p. 1, Abstract, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-que-Q-Q1-quote.png]]


#### Also stated as: How well can NLP models screen research reports for citation errors?

> [!info] Quotes
>
> "In this study, we aim to address this gap by developing an annotated corpus and NLP models toward automating citation integrity screening." (Sarol et al., 2024, p. 2, Introduction)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 2
> **Caption:** The quote from Sarol et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - The authors favored fine-tuned MultiVerS with the top 20 retrieved sentences because it performed best on the not|CLM C-C1 - The authors favored fine-tuned MultiVerS with the top 20 retrieved sentences because it performed best on the not accurate class and second best on the irrelevant class.]]
    - [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]
    - [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]

- [[sysrev/dgraph/claims/CLM - GPT-4 performed too poorly on the not accurate class for practical citation screening in the tested setup|CLM C-C2 - GPT-4 performed too poorly on the not accurate class for practical citation screening in the tested setup.]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]

- [[sysrev/dgraph/claims/CLM - MultiVerS classified citation accuracy better when it received human-annotated citation context as well as|CLM C-C3 - MultiVerS classified citation accuracy better when it received human-annotated citation context as well as human-annotated evidence, suggesting that more precise context selection could help.]]
    - [[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]
    - [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations better with gold evidence than top-20 retrieval, and improved with added gold|EVD E-F8 · Human-selected evidence improved classification more than context]]
    - [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations more accurately when its top-20 retriever found at least one human-annotated|EVD E-F9 · Finding annotated evidence went with more correct predictions]]

- [[sysrev/dgraph/claims/CLM - The tested NLP models were not yet accurate enough for routine citation screening|CLM C-C4 - The tested NLP models were not yet accurate enough for routine citation screening.]]
    - [[sysrev/dgraph/evidence/EVD - Fine-tuned PubMedBERT identified citation contexts in PMC-OA biomedical research reports but scored slightly below|EVD E-F1 · The citation sentence beat the trained selector]]
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo used 5-shot prompting to identify citation contexts in PMC-OA biomedical research reports but scored|EVD E-F2 · Prompting did not improve context selection]]
    - [[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]
    - [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]
    - [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]
    - [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.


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
