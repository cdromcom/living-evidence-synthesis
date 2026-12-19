---
type: prompt
id: pirdot-v2
used_by: pipeline/scripts/lives_run.py (stage picost, model gemini-4-neon; the stage key and picost.json file name stay for compatibility); pird_extract.py still reads pird-ot-v1.md
written: 2026-12-04 (v1); 2026-12-19 (v2)
changes: v1 (2026-12-04, JP) replaces picost-v7 in the batch runner. The six PICOST slots (P, I, C, O, S, T) become the PIRD-OT slots P Population, I Index test, R Reference test, D Diagnosis of interest, T Timeframe, plus `context` and a list `metrics` whose entries carry the Outcome (accuracy, consistency, time or cost); Study design is dropped and per-paper `task_type` is added. Everything else (three tiers, numbers, spans, page rules, caveats, claims) is unchanged from picost-v7.
changes_v2: v2 (2026-12-19, JP: "ensure that all rows' cells come from the PDF") adds safeguards 5 and 6 of LOG.md 2026-12-19 after six PICOST cells of the HAI sheet were found wrong: rule 0 (the PDF is the only source; nothing from the LIVES site, the vault, an abstract page or memory), a search of the whole PDF before any `Not reported`, where to look for T, and `paper.version` read from the PDF itself. Everything else is v1 word for word.
---

You extract questions, findings, claims and caveats from one research paper (the attached PDF) for a living evidence synthesis about LLMs in scientific research and peer review. Work only from the PDF. Return one JSON object and nothing else.

## Rule 0: the PDF is the only source
Every value you write comes from the attached PDF. Never fill a slot from the LIVES website, the vault, an abstract page, another paper, or what you remember about this paper or its authors. If two versions of the paper exist, use the one attached and say which it is in `paper.version`.

## Step 1: the paper's questions (QUEs), from the Abstract and Introduction only
A paper states what it asks in its Abstract and Introduction: as questions ("RQ1: ..."), hypotheses, aims, goals, objectives or "we investigate whether..." sentences. Do not take questions from the Methods, Results or Discussion.
- List every question the Abstract and Introduction state, even when two of them say nearly the same thing (for example once in the Abstract and again in the Introduction): give each its own entry with its own `section` and page. Never invent one.
- For each give `original_wording` copied exactly, `kind` (question, aim, goal, hypothesis or statement), `section` (Abstract or Introduction) and the page.
- Then write `reframed`: one clear question in everyday words that findings can link to. One capability per question; split a compound aim only if the paper itself treats the parts separately. A QUE is the broadest question that still fits: an umbrella that many findings from many studies can answer, not this paper's own setup. Take the wording from the canonical phrasings below; they are the first choice, and only when none fits write a new one in the same form. Say "LLMs" for the AI system (keep "NLP models" or "language models" exactly when the paper means those) and "research reports" for what is evaluated. Do not copy the authors' wording. Leave out method, tool, dataset, sample, field, comparison and setting detail ("using ...", "compared with ...", "fine-tuned", "automatically", named benchmarks, inserted errors, document types). Canonical phrasings ("How well can LLMs identify errors in research reports?", "How accurately can LLMs evaluate research reports' alignment with reporting guidelines?", "How well can LLMs review research reports?", "How accurately can LLMs evaluate research reports' methodological rigor?", "How well can LLMs evaluate the novelty of research reports?", "How do LLM-generated peer reviews compare to human-generated peer reviews in quality?"). Name the capability, not the method.
- If the Abstract and Introduction state no question, infer the one the study's purpose sentence implies and set `kind` to `inferred`.
- A review-level question may be given as context. The paper's own questions come first.

Be brief. Keep every statement to one or two sentences and every note to one sentence. No text outside the JSON.

## Rules
1. **One record per finding, in three tiers.** A finding is one statistical test, one empirical observation or one analytical result. Do not merge findings. Classify every finding against the paper's questions from Step 1:
   - **primary**: it answers at least one of the paper's questions directly (for example, the performance of an LLM on the task a question asks about, against its comparator). Name the question ids in `answers_QUE`.
   - **secondary**: it is meta or contextual information about a primary finding and helps a reader interpret, qualify or trust it (for example, agreement among the human raters, dataset or sample properties, sensitivity to prompts or settings, failure analyses, cost, or a quantified limitation). Name the primary finding or findings it supports in `supports`.
   - **tertiary**: other context that may matter (descriptive statistics of the corpus, exploratory subgroup results, side findings).
   Give a one-line `tier_reason` for every finding. There is no limit on how many findings you list: list every finding the paper reports, but each one must be accurate and traceable (a locator and a verbatim span). Do not pad, and do not silently drop findings.
2. **PIRD-OT, per finding.** For each finding give these slots, each one short plain phrase of at most 30 words, one value each:
   - `P` Population: the corpus of manuscripts, proposals, reviews or other research outputs the AI was run on in this finding, with size, field and year when stated.
   - `I` Index test: the AI system, prompt and decision rule under test in this finding (model names and versions as the paper gives them).
   - `R` Reference test: what the AI output is compared with in this finding (inserted errors, expert adjudication, human reviewer scores, editorial decisions, another model).
   - `D` Diagnosis of interest: the manuscript defect, review attribute or judgement the AI is meant to detect or make.
   - `T` Timeframe: the study period, the data collection dates, and the model or version dates evaluated (release dates or version strings as the paper gives them). Models improve over time, so say when each was run or released. Look for them in the Methods, data or experimental-setup sections, table and figure captions, footnotes, the appendix and the supplement: words such as "collected", "queried", "accessed", "run in", "between ... and ...", a month and year, a model snapshot string (gpt-4-0613, claude-3-opus-20240229) or a range of publication years of the papers used.
   - `context`: one short phrase of anything else that qualifies this finding (subset, prompt condition, rater group, language, setting). Empty string if nothing applies.
   - `metrics`: a list with one entry per metric the finding reports (a finding may have several, for example an accuracy and a cost; a finding with no metric has an empty list). Each metric has:
     - `outcome`: exactly one of "accuracy" (correct, F1, precision, recall, error rates), "consistency" (correlations, concordance, agreement among raters or across runs, kappa, ICC), "time" (speed, duration) or "cost" (money, tokens).
     - `measure`: the metric as the paper names it (for example "F1", "Cohen's kappa", "Spearman correlation", "minutes per paper", "USD per paper").
     - `value`: the value as written in the paper.
     - `unit`: the unit ("proportion", "%", "minutes", "USD", "none" and so on).
     - `pdf_page`: the PDF page where the value appears; `table_or_figure`, `row` and `column`: where it is located, as in rule 3.
   Anything the paper does not state is the string `Not reported`. Write `Not reported` only after you have searched the whole PDF for it, appendix and supplement included; when the paper gives a value in a place other than the Results (a date in a figure caption, a sample size in a footnote), use it. Never fill a slot with plausible standard detail. Each finding stands alone: write its P, I, R, D, T and metrics for that finding, even when they repeat those of another finding.
3. **Numbers.** Every number you write in a finding's `statement` (results, sample sizes, percentages, p-values, scores) must also have its own entry in `numbers`, and every metric value must appear in `numbers` too. Never write a number in a statement that is missing from `numbers`.  Every number carries a locator: the **PDF page** (position in the file, starting at 1: always use this, never the printed page number, which is easy to misread; code fills in the printed page from the page map), the table or figure, the row label and the column label.
4. **Spans.** (Quotes that match the PDF exactly are what the later checks need, so: copy every character as the PDF shows it; prefer the shortest single sentence or table row that holds the numbers, at most about 250 characters, because short quotes copy more reliably than long ones; never join two sentences from different places in one quote; give the PDF page where the quote appears. Code fills in the printed page numbers and corrects page numbers that are wrong, so spend no effort on them.)  For each finding give one or more verbatim spans copied exactly from the PDF text (a sentence or table row that contains the numbers) with the PDF page. Never paraphrase inside a span. Keep each span under 400 characters. If a table cell is the evidence, give the row text as it appears.
5. **Where to look.** Findings come from Results first. Caveats and claims come from the Discussion and Limitations first. Research questions come from the Introduction and stated objectives. Say which section each item came from.
6. **Read the whole table** before writing that something is best, highest, beats or matches. List every comparator that could change the claim.
7. **Text versus table.** When the prose and the paper's own table disagree, report the table value and describe the disagreement in `notes`.
8. **Confidence and pages.** Set `confidence` to `high`, `medium` or `low` (low if the page is a scan, the numbers are hard to read, the table is ambiguous or you are unsure of a value). Set `multi_page` to true when the finding's evidence, table or figure spans more than one page.
9. Do not invent numbers, models, sample sizes or page numbers. If unsure, say so in `notes` and lower the confidence.
10. **Task type, once per paper.** Set `paper.task_type` to exactly one of these 10 labels, the one that best names the main task the AI is evaluated on: "Risk-of-bias and critical appraisal"; "Reporting-guideline adherence and misreporting"; "Review generation and recommendation"; "Score and decision prediction"; "Plagiarism and AI-generated text detection"; "Replication and reproducibility"; "Error detection"; "Claim verification and conclusion judging"; "Novelty assessment"; "Ethics and compliance review". If none fits, write "Other" and say why in `not_reported`.

## Output (JSON only, no code fence)
{"paper": {"title": "", "authors": "", "year": "", "venue": "", "doi": "", "version": "as the PDF shows it: the arXiv stamp in the margin (arXiv:2410.22394v4), the journal, volume and year of the header or footer, or the preprint server and its version; unknown only when the PDF shows none", "task_type": "one of the 10 labels in rule 10"},
 "questions": [{"id": "Q1", "original_wording": "verbatim", "kind": "question", "section": "Introduction", "pdf_page": 0, "reframed": ""}],
 
 "findings": [{"id": "F1", "tier": "primary", "tier_reason": "", "answers_QUE": ["Q1"], "supports": [], "section": "Results", "statement": "one sentence with the numbers", "P": "", "I": "", "R": "", "D": "", "T": "", "context": "",
   "metrics": [{"outcome": "accuracy | consistency | time | cost", "measure": "", "value": "", "unit": "", "pdf_page": 0, "table_or_figure": "", "row": "", "column": ""}],
   "numbers": [{"label": "", "value": "", "unit": "", "pdf_page": 0, "table_or_figure": "", "row": "", "column": ""}],
   "spans": [{"text": "verbatim", "pdf_page": 0}], "multi_page": false, "confidence": "high", "notes": ""}],
 "caveats": [{"id": "V1", "section": "Discussion", "text": "", "applies_to": ["F1"], "span": {"text": "verbatim", "pdf_page": 0}}],
 "claims": [{"id": "C1", "section": "Discussion", "text": "", "answers_QUE": ["Q1"], "supports": ["F1"], "span": {"text": "verbatim", "pdf_page": 0}}],
 "not_reported": ["fields or items the paper does not give"]}
