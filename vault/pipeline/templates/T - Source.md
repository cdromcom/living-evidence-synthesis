---
dg_type: "Source"
status: "test, not validated"
cssclasses:
  - "src-page"
displayTitle: # "<Author et al. year> - <short title>"
keywords:
rating: "not rated"
tags:
  - "dg/source"
doi:
license:
license_source:
oa_status:
citationCount:
citationCountSource:
predatoryPublisherFlag:
critiqueStatus:
authors:
authorTrackRecord:
pubType:
selfCitationRate:
selfCitationChecked:
doajListed:
pubpeerCommentCount:
crossNodeChecked:
crossNodeCorroborated:
nameConsistency:
nameConsistencyNote:
apaTitle: # the full paper title; the site shows it as the page title
apaContainer:
apaYear:
apaVolume:
apaArticleNumber:
apaLandingUrl:
apaAuthors: # list of given and family names
peerReviewStatus:
peerReviewNote:
curatedWithModel:
curatedWithModelDate:
citekey:
nodeTypeId:
nodeInstanceId:
title: # the full paper title
venue:
written_by:
prompt:
judged_by:
run_id:
checked_by:
queNodes: # one 'draftID: nodeID' line per QUE of the paper (src_node_props.py)
evdNodes:
clmNodes:
cvtNodes:
---

> [!success] **Summary**
> **Question:** <the question in plain words>
>
> **Method:** <the method in one sentence>
>
> **Results:** <the main results>
>
> **Claims:** <the claims>
>
> **Caveats:** <the caveats>

### ❓ Questions

- [[sysrev/dgraph/questions/QUE - <question>|QUE <draftID> - <question>]]

### 🔬 Methods

- **Design:** <one-line head, at most 20 words>
  - <one detail sentence with its citation (Section N, p. N)>

- **Population (P):** <one-line head>; see the Sample table.
  - <detail>

**Sample**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | <N> | <details (Section N, p. N)> |
| Screened out, <reason> | <N> | <details> |
| Final sample | <N> | <details> |

- **Index test (I):** <one-line head>; see the Tools table.
  - <detail>

**Tools**

| Type | Tool |
| --- | --- |
| LLMs | <tool>: <what it did> |
|  | <next tool of the same type> |
| Scripts & Packages | <tool>: <what it did> |

- **Reference test (R):** <one-line head>
  - <detail>

- **Diagnosis of interest (D):** <one-line head>
  - <detail>

- **Outcome (O):** <one-line head>
  - <detail>

- **Timeframe (T):** <one-line head>
  - <detail>

- **Procedure**
  1. <step, active voice, one action per step>
  2. <next step>

**Table <N>, p. <N>:** <one-line description of a table copied from the paper>

| <copied header> | <copied header> |
| --- | --- |
| <cell> | <cell> |

> [!grounding]- Grounding screenshot: Table <N>, p. <N>
> **Caption:** <the PDF caption>
>
> **Source:** <Author year>, Table <N>, p. <N>.
>
> ![[<citekey>-src-table<N>-p<PDF page>.png]]

### 📊 Evidence

- [[sysrev/dgraph/evidence/EVD - <headline>|EVD <draftID> · <headline>]]

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - <claim>|CLM <draftID> - <claim>]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - <headline>|CVT <draftID> - <complete caveat>]]

<!-- No horizontal rule after Caveats (JP, 2026-12-21). -->

## Quality signals

<Table of the quality signals with their value, where the answer comes from, and the evidence key. Written by the pipeline.>

## Quality appraisal

<Risk-of-bias and validity rows, each with a quote, a page, and an S-key. Written by the pipeline.>

## TRIPOD-LLM reporting

<The paper-level TRIPOD-LLM table (items 1 to 18), each row with a quote, a page, and an S-key. Written by the pipeline.>

<!-- Keep a blank line before **Sample** and **Tools**: the site finds the Tools table by a paragraph that reads "Tools" and adds the paper's prompts to it as a "Prompts" row. Keep the three H2 names above exactly as written and without emoji: the site cuts these sections out of the article and opens them in the right sidebar, and the quality tags are read from them. The pipeline adds the Evidence provenance, AI use, and Properties blocks last. -->

<!-- Long lists (6 or more linked nodes) get 2 to 6 group headings, "#### Label", added by group_lists.py after reverse_links.py (JP, 2026-12-21). Write the list flat; do not add the headings by hand. -->
