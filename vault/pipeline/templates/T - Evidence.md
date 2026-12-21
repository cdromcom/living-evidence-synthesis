---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - <the complete evidence statement, long form, past tense>"
evd_tier: # primary | secondary | tertiary (see Spec - EVD tiers)
evd_tier_reason: # one sentence
supports_CLM: # links to the claims this evidence supports
refutes_CLM: # links to the claims this evidence refutes
created:
updated:
nodeID:
draftID: # for example E-F1
title: # the short headline, same as the file name without "EVD - "; no page or table citation such as "(Table 2, p. 4)" (JP, 2026-12-14)
summary: # the headline plus the result, for hover tooltips
source: # "[[sysrev/dgraph/source/<citekey>|<Author year>]]"
citekey:
run_id:
tags:
  - "dg/evd"
  - "paper/<citekey>"
page: # printed page of the quote
check_detail_check:
check_decision_model_score:
check_writing_rules:
check_review_status:
drafted_by:
checked_by:
cssclasses:
  - dg-node
appraisal_overall: # written by node_props.py
tripod_llm_pct: # written by node_props.py
taskType: # written by node_task.py
---

## Source

[[sysrev/dgraph/source/<citekey>|<Author year>]]

## Evidence

<The complete evidence statement in the past tense. Plain paragraph, not a quote and not a callout: the site shows it in the Paraphrased Quote tab of "Provenance", next to Original Quote and Original Screenshot. The site hides ## Other Notes and drops each **Caption:** line.>

> "<verbatim quote>" (<Author>, <year>, p. <N>, <section>)

> [!grounding]- Grounding screenshot: quote, p. <N>
> **Caption:** The quote from <Author>, <year>, p. <N>, <section>, highlighted on the page.
>
> ![[<citekey>-evd-<draftID>-quote.png]]

> [!grounding]- Grounding screenshot: Table <N>, p. <N>
> **Caption:** Table <N> of <Author year>, the table that the numbers come from.
>
> ![[<citekey>-src-table<N>-p<PDF page>.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** <D>.
>
> **Outcome measured:** <each metric with its value and PDF page>.
>
> **Index test (AI system):** <I>.

### How?

> **Reference test:** <R>.

### When?

> **Timeframe:** <T, or "not reported">.

### Who?

> **Population:** <P>.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/<citekey>#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| <measure> | <value> | <unit> | <page> |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - <headline>|CVT <draftID> - <complete caveat>]]: <one-line reason>

## Supports Claim(s)

<!-- Long lists (6 or more linked nodes) get 2 to 6 group headings, "#### Label", added by group_lists.py after reverse_links.py (JP, 2026-12-21). Write the list flat; do not add the headings by hand. -->

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - <claim>|CLM <draftID> - <claim>]]: <one-line reason>

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - <claim>|CLM <draftID> - <claim>]]: <one-line reason>

<!-- Leave out Refutes Claim(s) when no claim is refuted. The pipeline adds the AI use footer (call_logger.py footer) and the Properties table (props_table.py) last; the site shows both through the "About this node" line. On the site the Evidence section becomes three tabs: Revised Quote (the statement), Original Quote (the plain > quote), Original Screenshot (the foldable grounding callouts). -->
