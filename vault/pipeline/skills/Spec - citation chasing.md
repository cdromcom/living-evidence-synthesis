---
author: Claude Sonnet 5.5, for JP
created: 2026-12-01
page_type: spec
status: plan only, not run (JP, 2026-12-01: "Just plan this citation chasing process, but DON'T execute it")
---

# Citation chasing for the living review: plan

**Goal.** Use every relevant paper (not only 10) as a starting point; collect the papers it cites (backward) and the papers that cite it (forward); deduplicate against everything already found; screen; repeat on the new relevant papers. PRISMA 2020 reports this as "other methods" (citation searching), with its own flow numbers.

## Tools that are free and not limited to 10 papers
Checked today (web search): citationchaser, OpenCitations. The rest is from memory and must be tested before use.

| Tool | Gives | Access | Notes |
|---|---|---|---|
| OpenAlex API | `referenced_works` of each paper (backward); filter `cites:W1\|W2\|...` (forward); `openalex:W1\|W2\|...` and `doi:a\|b\|...` filters fetch records in batches of up to 50 | free; an API key raises the daily budget (the key goes in ~/.config/lives-ai-raters/.env) | broadest coverage including preprints; best main engine |
| Semantic Scholar Graph API | references and citations of a paper with pagination; a batch endpoint for many papers | free; a key is advised (keyless calls returned 429 in the 2026-11-30 test) | second opinion; includes arXiv ids |
| OpenCitations Index (v2) | citations and references by DOI | open data, [api.opencitations.net/index/v2](https://api.opencitations.net/index); a token is optional | one DOI per call, pace about 0.4 s per call; DOI-based only |
| Crossref REST API | reference lists deposited by publishers (backward only) | free | many records have no reference list |
| Europe PMC | citations and references of PubMed and PMC items | free | biomedical only |
| NIH iCite / PubMed elink | forward citations by PMID | free | PubMed only |
| The Lens API | reference and citation data | JP has a token | what [citationchaser](https://cran.r-project.org/web/packages/citationchaser/index.html) (open-source R package, forward and backward chasing through the Lens API) uses; no article-count limit was found in its documentation, the Lens plan limits are not checked |
| Undermind `search_papers` (citations, references) | semantic ranking of papers citing or cited by up to 10 seeds per call | in the connector | a complement for a few key papers, not the main engine |

Open-source helpers (from memory, check before use): pyalex (OpenAlex client for Python), semanticscholar (Python client), habanero (Crossref client), ASReview Lab (active-learning screening, relevant for the classifier step).

## Process (one round)
1. **Seeds.** Every paper you labeled yes in the candidate tabs, plus the 25 seed papers (`config/seed_abstracts.json`, Log 2026-12-04) and the studies already in the vault. Each round only chases papers not chased before (the state keeps a list of chased DOIs).
2. **Resolve identifiers.** DOI to OpenAlex id in batches of 50 (and to a Semantic Scholar id in batches). Papers without a DOI are matched by title.
3. **Backward.** OpenAlex returns `referenced_works` with each seed; fetch those records in batches of 50. Cross-check with Semantic Scholar and OpenCitations references; keep the union.
4. **Forward.** OpenAlex `cites:` filter in batches of 50 seeds with cursor paging (for seeds with many citers, one seed per call); cross-check with Semantic Scholar citations and OpenCitations.
5. **Merge and count.** One record per paper. Columns: found via (backward, forward), which seeds, and how many seeds link to it (cited by N seeds, cites N seeds). A paper linked to several relevant seeds is ranked higher, because that is the strongest hint of relevance.
6. **Limits.** 2023-01-01 to the run date (JP, 2026-12-04; JP is not sure about the origin policy for this date), English, journal articles, preprints, conference papers and reports. Retracted papers are kept and flagged.
7. **Deduplicate.** The same machinery as the other searches: DOI, normalized title, title match of 92% or more, against everything seen so far (Elicit, Undermind, Boolean searches, earlier citation rounds). Duplicates are counted per source for the flow diagram.
8. **Screen.** Title and abstract are screened like every other source (since 2026-12-21): Claude Sonnet 5.6 decides with the approved PIRD-OT prompt (sha8 `5c92a023`; relevance 2 or 3 include, 1 maybe, 0 exclude), Perplexity Decider 1.3 rates beside it and decides when Sonnet 5.6 gives no answer, and Claude Opus 5.6 gives a second opinion on every include and maybe (a 0 marks the row "likely no", grey; it never changes the Decision). Why: on JP's 447 labeled records Sonnet 5.6 then Opus 5.6 sent 132 records to JP and found 85 of the 86 relevant records (recall 0.988, precision 0.64), against 84 of 86 and precision 0.60 for Haiku 5.5 then Opus 5.5 (full numbers in `Skill.md`, "Screening candidate papers: current process"). From 2026-12-19 to 2026-12-21 Haiku 5.5 decided with an Opus 5.5 second opinion. Earlier: Perplexity Decider 1.3 decided with `config/screen_prompt_2026-12-04.txt`, Sonnet 5.5 as a second opinion (JP, 2026-12-04). Result tab: "Candidates by source: Citation chasing" (one tab per source since 2026-12-04; duplicates stay in the tab with Decision "duplicate"), colored like the other candidate tabs, with the new columns from step 5.
9. **Label.** You say yes or no (human-AI together: Claude proposes the order, you decide). Yes papers become seeds for round N+1.
10. **Stop** when a round yields no new yes papers (suggested rule; confirm with the co-reviewer).
11. **Log.** One row per round in the tab Search log: seeds chased, backward and forward records found per tool, duplicates removed, new records, labeled yes.

## Living updates
Forward chasing is re-run weekly for the yes papers only (new citers appear over time), using the creation date filter so that only new records are fetched; backward chasing is needed once per paper.

## Size and cost (estimate, not measured)
100 yes papers with about 40 references and about 50 citers each give about 9,000 records before deduplication. That is a few hundred API calls: small for OpenAlex with a key. The Sonnet 5.5 batch screen of those records costs about USD 0.002 per record (`docs/LOG-Screening.md` item 19: 770 records, USD 1.48), so 9,000 records are about USD 17 (my arithmetic, an estimate), and it runs in batch mode.

## Risks
Reference lists are missing for some papers and coverage differs between tools (hence the cross-checks); preprint and published versions have different DOIs (title matching handles most); citation counts grow over time; keyless OpenAlex has a very small daily budget; OpenCitations is DOI-only.

## Not done
Nothing in this plan has been run. No script exists yet. It starts when you say so, after you have labeled the first tabs.
