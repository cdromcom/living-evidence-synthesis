# Preview: edits to Roam page `protocol/sysrev-llm-app 📋` (page uid `oga3SGWoJ`, graph megacoglab)

Status: APPLIED to Roam on 2026-12-01 (JP approved; Rayyan made optional; weekly-then-monthly cadence; Europe PMC preprint claim removed because the Wikipedia page does not support it). Text below is the original preview. I only read the page. After you approve (or edit this file), I will change the blocks listed below with `update_block` / `create_block`, one change at a time, and add a byline `^^claude^^, [[December 2nd, 2026]]` to each new block.

Where the new text comes from: the screening workbook (tabs ABOUT, Search log, Analysis) and the work of 2026-11-30 to 2026-12-01. Numbers are copied from the Search log tab. Anything in [brackets] is a decision or a fact I could not confirm; each is repeated in the last section.

Wording: the reviewer role is "Human Expert" in all new text. The old text says "the two human reviewers"; I only changed those phrases inside the blocks I rewrite.

---

## Change 1. Status line (block `9Xefg_VmK`)

OLD
> Systematic review protocol. Exported 2026-10-21

NEW
> Systematic review protocol. Exported 2026-10-21; search and screening methods revised 2026-12-02 (see Methods b and c).

---

## Change 2. AI disclosure (block `OofcPZC8G`)

OLD
> AI disclosure: Claude Opus 5.5 scaffolded writing [[October 20th, 2026]] and [[October 21st, 2026]], but human verified once line-by-line and text is human-owned

NEW
> AI disclosure: Claude Opus 5.5 scaffolded writing [[October 20th, 2026]] and [[October 21st, 2026]], but human verified once line-by-line and text is human-owned. Claude Sonnet 5.5 drafted the revisions to the search and screening methods on [[December 2nd, 2026]]; [the Human Expert has not yet verified them line by line].

---

## Change 3. Objective 3: update schedule (block `Fcoy1O198`)

OLD
> Maintain the synthesis as a living, open and community-driven systematic review, updated every six months as new benchmarking experiments appear.

NEW
> Maintain the synthesis as a living, open and community-driven systematic review. The Elicit and Undermind searches run weekly; the database searches are re-run [every six months]. Each update adds a dated tab to the screening workbook.

---

## Change 4. Publication-date limit inside the PubMed paragraph (block `B7ksVqL3y`, one sentence)

The old text says searches cover 2018 onward in this block, but the eligibility criteria and the searches actually run use 2020. I would change only this sentence and keep the rest of the block as it is.

OLD (sentence)
> We will apply a publication-date limit of January 1, 2018 onward and no language or publication-type filters at the search stage.

NEW (sentence)
> We applied a publication-date limit of January 1, 2020 onward and no language or publication-type filters at the search stage.

---

## Change 5. Preliminary search and initial hits (blocks `W_-oUsvM3`, child `5hKz9W9Lc`)

OLD
> 1,627 results on [PubMed](https://tinyurl.com/sysrevllmapp)
>   https://tinyurl.com/sysrevllmapp

NEW (replace both blocks with one parent and a table; the table is from the Search log tab of the screening workbook)
> Search results to 2026-11-30 (version 4 boolean strings, records from 2020-01-01; "new" = after removing duplicates of records already seen):
>
> | Source | Search | Hits (whole search) | Fetched | Duplicates removed | New | Include (embedding vote) |
> |---|---|---|---|---|---|---|
> | PubMed | Boolean v4 | 5,117 | 5,113 | 163 | 4,950 | 440 |
> | Europe PMC | Boolean v4 | 4,856 | 4,856 | 4,374 | 482 | 3 |
> | ACL Anthology | Boolean v4 | 1,391 | 1,391 | 41 | 1,350 | 38 |
> | OpenAlex | Boolean v4 | 29,969 | 29,969 | 4,421 | 25,505 | 1,069 |
> | arXiv | Boolean v4 (21 categories) | 3,873 | 0 (not fetched yet) | | | |
> | Elicit | AI search (4 natural-language searches) | | 800 | 619 | 181 | 157 |
> | Undermind | AI search (sample-abstract and deep searches) | | 1,072 | 897 | 175 | 156 |
>
> The first PubMed string (1,627 results, https://tinyurl.com/sysrevllmapp) was the preliminary search before the version 4 strings.

---

## Change 6. Databases to be searched and search dates (parent `RZDz0i1iw`, children `y6NkFZWW3`, `y9Lqwsr9V`, `rgwWPDGtC`, `bb4OlPmqR`, `RWZHXjFjv`, `R0vW9D715`, `eCbGEhQYS`, `WnTGvPq-N`, and `TRWv_GKTI`)

OLD (parent)
> We will search six sources, because the evidence spans biomedicine, computer science and information science:

OLD (children, in order): PubMed/MEDLINE; arXiv (categories cs.CL, cs.AI, cs.DL, cs.LG); ACL Anthology; Scopus; medRxiv; Google Scholar (first 200 results); Elicit; Undermind.ai.

OLD (search dates)
> Search dates: we will run the initial searches in December 2026, covering records from January 1, 2018 onward. Because this is a living review, we will re-run the searches every six months and record the date of each run.

NEW (parent)
> We searched four databases with a boolean string and two AI search tools, because the evidence spans biomedicine, computer science and information science:

NEW (children)
1. PubMed/MEDLINE: biomedical evaluation studies (e.g., reporting-guideline and risk-of-bias benchmarks).
2. Europe PMC: biomedical literature and preprints. [Check which preprint servers it covers before we cite medRxiv through it.]
3. ACL Anthology: natural language processing conference papers (e.g., LREC-COLING).
4. OpenAlex: a multidisciplinary index of journal articles, conference papers and preprints, searched through its API. It returned the most records (29,969) and holds most of the computer-science and information-science papers.
5. Elicit: AI-assisted scholarly search engine and systematic review platform (semantic search).
6. Undermind: AI-assisted scholarly search engine (semantic search, including searches seeded with abstracts of the seed papers).
7. arXiv (categories cs.CL, cs.AI, cs.DL, cs.LG and 17 others): the boolean string found 3,873 records on 2026-12-01, but we have not fetched or screened them. [We plan shorter PICOST queries for arXiv; this is not done.]
8. Scopus, medRxiv (searched directly) and Google Scholar were in the first draft. [They are not part of the searches run so far. Decide: keep them as planned searches, or remove them and say why.]

NEW (search dates)
> Search dates: the version 4 boolean searches ran on 2026-11-30 (PubMed, Europe PMC, ACL Anthology) and 2026-12-01 (OpenAlex, arXiv), covering records from 2020-01-01 to 2026-11-30. Elicit ran on 2026-11-24 and 2026-11-30; Undermind ran on 2026-11-30. The first Elicit and Undermind update covered 2023 onward; since 2026-12-01 these searches cover 2020 onward. From 2026-12-08 Elicit and Undermind run every Tuesday at 14:00, and each run is logged in the Search log tab. [The boolean searches are re-run every six months.]

---

## Change 7. Search strategy for the other databases (parent `7B0gWfn-G`; children `t8lPmZUr0`, `OPqkcBm2t`, `Q3KCRbCuc`, `8Llz8yMNg`, `BnoNgYrFu`, `RwxgDACFm`, `lOx8lUxXA`)

OLD (parent)
> We will translate the PubMed string for each source and document every translation in the appendix:

OLD (children): Scopus (TITLE-ABS-KEY); arXiv (free text, API, four categories); ACL Anthology (keyword search); medRxiv (advanced search); Google Scholar (simplified string); "We will ask a UMD librarian to check every translation."

NEW (parent)
> We translated the PubMed string for each source and keep every string with the search code in the project repository [link to be added]:

NEW (children)
- Europe PMC: the same concept blocks in its query syntax, restricted to 2020-01-01 to 2026-11-30.
- ACL Anthology: keyword searches of titles and abstracts.
- OpenAlex: the same concept blocks as a title-and-abstract search through the API, restricted to 2020-01-01 to 2026-11-30.
- arXiv: free-text terms only (no controlled vocabulary), through the arXiv API, with the long string over 21 categories; shorter PICOST queries are planned.
- Elicit and Undermind: natural-language searches written from the review question and from sample abstracts of the seed papers; the queries are stored in `config/screening_queries.json` in the pipeline repository.
- We will ask a UMD librarian to check every translation.

---

## Change 8. Data management (blocks `BRoePWube`, `gxAKhbk67`, `Qp1tXYjQq`)

OLD (`BRoePWube`)
> We will export records from every database (RIS or BibTeX) and import them into Zotero, recording the source and search date for each batch. We will remove duplicates in two passes: automatically by DOI, PMID and arXiv identifier, then manually by title, first author and year. Because many studies appear first as preprints, we will link preprint and published versions of the same study and treat them as one study, using the most recent version for extraction.

NEW
> Each search run adds its records to a Google Sheets screening workbook, one dated tab per source and update, with the source, search and run date recorded for every record. We remove duplicates automatically by DOI, PMID, OpenAlex identifier and normalized title, both within a run and against the list of records seen in earlier runs; the removed records are kept in a Duplicates tab with the reason. Because many studies appear first as preprints, we will link preprint and published versions of the same study and treat them as one study, using the most recent version for extraction. We will import the records the Human Experts accept into Zotero for full-text retrieval and extraction.

OLD (`gxAKhbk67`)
> We will import the de-duplicated records into Rayyan for blinded title/abstract and full-text screening and log our decisions and exclusion reasons there. We will record counts at each stage for the PRISMA 2020 flow diagram and produce a new flow diagram for each living-review update.

NEW
> The Human Experts label each record yes or no in the workbook (column "JP: relevant? (yes/no)" and a note column), and the Analysis tab computes agreement statistics from those labels. [Full-text screening in Rayyan, or in the workbook: to decide.] We will record counts at each stage for the PRISMA 2020 flow diagram and produce a new flow diagram for each living-review update.

OLD (`Qp1tXYjQq`): unchanged.

---

## Change 9. Study selection process (blocks `AJwNNH7Zv`, `Dsm6sV9-6`, `Jcd8im863`; the numbered list `xf0CPQj5M` stays)

OLD (`AJwNNH7Zv`)
> At both stages, an AI assistant (a large language model given the eligibility criteria) will make the first pass: an include, exclude or unsure decision for each record, with a short reason quoting the record. Elicit includes an AI-assisted screening workflow whereby a human expert/screener can approve or disapprove of the AI-labeled screening decisions. For hits from other platforms and databases,  the two human reviewers (the lead author and Joel Chan, PhD), will each review every record independently in Rayyan, adding to and correcting the AI's decision. We will not exclude any record on the AI's decision alone.

NEW (replaces the block with one parent and four children)
> At the title and abstract stage, three automated steps rank the records, and Human Experts (the lead author and Joel Chan, PhD) label them in that order:
> - Embedding screen. Three local embedding models (EmbeddingGemma 2, harrier-oss-v1-0.6b and DNA-VL-STEER-2B) embed each record's title and abstract (the title alone when no abstract is available) and measure its similarity to the nearest of the 28 seed papers. A model votes "similar" when the similarity is at or above its threshold, which is the 10th percentile of the seed papers' similarity to their nearest other seed paper. The decision is include (two or three votes), maybe (one vote) or exclude (no votes). The large OpenAlex set was scored by two models; there, include means both models voted similar and maybe means one did. We also record the margin over thresholds (the mean, over the models that ran, of the similarity minus that model's threshold) so that records can be sorted. The embedding screen measures closeness to the seed papers, not eligibility.
> - Title-only checklist. Claude Haiku 5.5 reads each title only (through the Anthropic batch API) and answers four questions: whether the title names an AI system (ai), whether the AI evaluates research outputs (research_objects), whether the title indicates a comparison with human experts or a reference standard (benchmark), each yes, no or unclear, and a relevance score from 0 to 3. We use these answers only to sort and to help the Human Expert; they do not decide anything. For 15,970 titles the batch cost $0.56.
> - Human Expert labeling. The Human Expert sorts the records by margin from high to low, labels each record yes or no from the top, and stops when about 50 records in a row are labeled no. The margin at that point is the cutoff, and we report it. [We will check the cutoff against all labels.]
> - Classifier (planned, only with the Human Expert's approval). A small classifier (logistic regression) on the similarity scores, the margin and the checklist answers, trained on the Human Expert labels, with a recall target of 99 to 100 percent. We have not run it.

OLD (`Dsm6sV9-6`)
> Before full screening, we will calibrate on 50 records and refine the guidance until Cohen's κ reaches at least 0.75. We will resolve disagreements by discussion until consensus, and a third reviewer [to be named] will adjudicate any that remain.

NEW
> Before full screening, we will calibrate on 50 records and refine the guidance until Cohen's κ reaches at least 0.75. [One Human Expert (the lead author) has labeled records so far; the second Human Expert's independent labels are still to be collected.] We will resolve disagreements by discussion until consensus, and a third reviewer [to be named] will adjudicate any that remain.

OLD (`Jcd8im863`)
> We will log the AI's first-pass decisions next to our final decisions and report, for each stage, human–human agreement (κ), AI–human agreement, and the AI's sensitivity for the studies we included. We will report AI use following the Cochrane, Campbell, JBI and CEE position statement (Flemyng et al., 2025).

NEW
> We keep the embedding votes, the margin and the title-only checklist answers next to the Human Expert's labels, and report, for each model and rule, sensitivity, specificity, precision and F1 against the Human Expert labels, plus human–human agreement (κ) once the second Human Expert has labeled. The screening workbook's Analysis tab computes these (sections C to F). So far the Haiku title screen, on the first 88 labeled records (14 yes, 74 no), kept all 14 yes records at "relevance 2 or more" (sensitivity 1.00, specificity 0.61, precision 0.33); these are early, rough figures and we will replace them with final ones. We will report AI use following the Cochrane, Campbell, JBI and CEE position statement (Flemyng et al., 2025).

### New sentence about records below the cutoff (new child block under `xf0CPQj5M`'s sibling list)

The old text says: "We will not exclude any record on the AI's decision alone." The stopping rule means records ranked below the cutoff are not read one by one. Proposed new block, to replace that old sentence:

> Records ranked below the Human Expert's cutoff are not screened one by one. We report how many there are, the cutoff margin, the number of yes labels found in the last 100 records read, and the classifier's estimate of how many eligible studies remain below the cutoff. [Decision for the Human Expert: accept this change to "no record is excluded on the AI's decision alone", or label every record.]

---

## Not changed
Population, intervention, comparator, outcomes, exclusion criteria, grey literature, other strategies (backward and forward citation searching, community submissions), extraction, risk of bias, data synthesis, references (no new references added), conflicts and funding.

## Open decisions and facts I could not confirm (all in brackets above)
1. Cadence of the boolean re-runs ([every six months]): the weekly job covers only Elicit and Undermind.
2. Scopus, medRxiv (direct) and Google Scholar: keep as planned or remove.
3. Europe PMC and medRxiv coverage: I did not check which preprint servers Europe PMC indexes.
4. Rayyan: drop, or keep for full-text screening.
5. Second Human Expert's labels and the calibration step (κ at least 0.75): not started.
6. Stopping rule versus "no record excluded on the AI's decision alone": the stopping rule needs your explicit acceptance.
7. Search log counts for Elicit (181 new) and Undermind (175 new) add to 356, while the ABOUT tab and the 2pm tab list 533 new papers for the same update. I have not reconciled these; I used the Search log values in Change 5.
8. Link to where the search strings are stored in the repository.
9. The AI disclosure line (Change 2) says the Human Expert has not verified the new text yet; change it once you have.
10. Pangram: I left it out of the protocol. The abstracts of the 115 Elicit papers are ready for a Pangram 4.1 bulk run, which was refused for insufficient credits; tell me if an AI-writing check belongs in the protocol.
