---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - <the question as worded in the paper>" # a merged question lists every wording
overarchingRQ: # link to the overarching research question page (written by write_nodes.py)
created:
updated:
nodeID:
draftID: # for example Q-Q1
title: # the question itself, ending with a question mark (also the file name, without the mark)
summary: # the question itself (written by node_props.py)
source: # "[[sysrev/dgraph/source/<citekey>|<Author year>]]"
citekey:
run_id:
tags:
  - "dg/que"
  - "paper/<citekey>"
page:
check_detail_check:
check_writing_rules:
check_review_status:
drafted_by:
checked_by:
cssclasses:
  - dg-node
appraisal_overall: # written by node_props.py
tripod_llm_pct: # written by node_props.py
taskType: # written by node_task.py
que_tier: # primary | secondary | tertiary (see Spec - QUE tiers); written by node_props.py
que_tier_reason: # one sentence; written by node_props.py
answers_RQ: # primary only: the PIRD-OT letters of the overarching question that an answer fills, for example P, I, O; written by node_props.py
---

## Question

<!-- The site shows this section under the heading "Provenance" with three tabs, Paraphrased Quote | Original Quote | Original Screenshot (JP, 2026-12-14; the same on EVD, CLM, QUE and CVT pages); each "Also asked in <paper>" section becomes "Provenance: <paper>" with the same three tabs. Quote screenshots are cropped to the highlighted text only (crop_to_highlight.py). -->

<The question, in its canonical wording.>

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/<citekey>|<Author year>]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "<verbatim quote>" (<Author>, <year>, p. <N>, <section>)

> [!grounding]- Grounding screenshot: quote, p. <N>
> **Caption:** The quote from <Author>, <year>, p. <N>, <section>, highlighted on the page.
>
> ![[<citekey>-que-<draftID>-quote.png]]

#### Also stated as: <another wording of the same question in this paper>

> [!info] Quotes
>
> "<verbatim quote>" (<Author>, <year>, p. <N>, <section>)

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - <claim>|CLM <draftID> - <claim>]]: <one-line reason>
    - [[sysrev/dgraph/evidence/EVD - <headline>|EVD <draftID> · <headline>]] (supports): <one-line reason>

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - <claim>|CLM <draftID> - <claim>]]

<!-- Leave out "Also stated as" when the paper words the question once. The link to the overarching question is the overarchingRQ property only: the site drops an "Overarching Question" subsection, so do not add one. On the site the Question section becomes tabs (Question, Original Quote, Original Screenshot), and the claim links under Supported By and Refuted By show without their reasons. Leave out a stance section that has no claims when the other one has claims: never write "None recorded" under one heading while the other lists claims, because the page then reads as unanswered (design review fix 2, 2026-12-20). With no claim either way, keep only "## Supported By" with the line "No claim from this paper answers this question yet." build-graph.mjs reads both headings as CLM to QUE edges (supports, refutes). -->
