---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5 # shown on the site as Weighted Evidence; placeholder until a person rates the claim, so do not read it as a rating
aliases:
  - "CLM - <statement>" # the file name and title are the same statement, 10 to 200 characters
supports_QUE: # links to the questions this claim supports
refutes_QUE: # links to the questions this claim refutes
created:
updated:
nodeID:
draftID: # for example C-C1
title: # the statement itself, general present tense; general subject first, a name may follow as "like X" (JP, 2026-12-05)
summary: # one or two sentences for hover tooltips
source: # "[[sysrev/dgraph/source/<citekey>|<Author year>]]"
citekey:
run_id:
tags:
  - "dg/clm"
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
---

## Claim

<The claim statement. When it repeats the title word for word the site leaves this section out.>

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/<citekey>|<Author year>]]

### Snippet: Quote(s) & Screenshots

<!-- The site joins ## Claim (the Paraphrased Quote tab) and this section into one: heading "Provenance" with three tabs, Paraphrased Quote | Original Quote | Original Screenshot (JP, 2026-12-14; the same on EVD, CLM, QUE and CVT pages). Keep this heading: write_nodes.py and vault_to_gsheet.py read it. -->

> [!info] Quotes
>
> "<verbatim quote>" (<Author>, <year>, p. <N>, <section>)

> [!grounding]- Grounding screenshot: quote, p. <N>
> **Caption:** The quote from <Author>, <year>, p. <N>, <section>, highlighted on the page.
>
> ![[<citekey>-clm-<draftID>-quote.png]]

### Supporting Evidence

<!-- Long lists (6 or more linked nodes) get 2 to 6 group headings, "#### Label", added by group_lists.py after reverse_links.py (JP, 2026-12-21). Write the list flat; do not add the headings by hand. -->

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - <headline>|EVD <draftID> · <headline>]]: <one-line reason>

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - <headline>|EVD <draftID> · <headline>]]: <one-line reason>

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - <question>|QUE <draftID> - <question>]]: <one-line reason>

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - <question>|QUE <draftID> - <question>]]: <one-line reason>

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - <headline>|CVT <draftID> - <complete caveat>]]

<!-- Leave out Refuting Evidence, Supports Question(s), or Refutes Question(s) when empty. The site shows each H3 here as its own section; Claim, Snippet, Supporting Evidence, and Refuting Evidence start open. -->
