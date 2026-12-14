| AI disclosure | |
|---|---|
| Model | Claude Opus 5.5 (`claude-opus-5-5`), running as a subagent in Claude Code (CLI) on JP's Mac |
| Date | 2026-12-11 |
| What I read | `docs/plan-structured-text-first-and-two-parser-check-2026-12-11.md`, `docs/workflow-extraction-ratings-verification-2026-12-05.md`, `scripts/pdf_pages.py`, `scripts/numbers_on_pages.py`, `stage_spans` in `scripts/lives_run.py`, the `picost.json`, `manifest.json`, `numbers_check.json` and `verification.json` files of the latest run of each of the 41 papers, `provenance/seed-paper-licenses.json` |
| What I wrote and ran | New scripts `scripts/number_recheck.py`, `scripts/fulltext_sources.py`, `scripts/flag_outcomes.py`. Outputs: `provenance/number-recheck.json`, `provenance/fulltext-sources.json`, `provenance/flag-outcomes.json`. No pipeline file was edited. No model was called. Network calls (fulltext_sources.py only): OpenAlex, Europe PMC, api.biorxiv.org, Crossref, HEAD requests to arxiv.org and Europe PMC; no full text was downloaded. |
| Limits | The 133/59 raster-image split and the 14/27 span-overlap split in section 3 came from one-off checks that are not stored in the output files. Every inconsistency in section 1 is a candidate for JP to check on the page, not a proven error. PyMuPDF's table finder found metric tables in only one paper, so most table checks did not run. A1 counts a source as present from metadata or a HEAD answer; it did not open the XML or HTML. B0 did not run a second parser (pdfplumber is not installed); its conclusion about a second parser is drawn from page images and text-layer checks, not from a parser comparison. Two of the 41 PDFs (Ko et al. 2026, Lal et al. 2025) could not be found on disk (moved since their run, no file with the same sha256 or name), so they are missing from sections 1 and 3. 12 other PDFs had moved and were found by sha256. |
| User prompt | "The pipeline edits seem good to be. ... Items 4, 5, and 6 are good to run too. I approve." |

# Number checks by code (idea 6), structured-text coverage (plan step A1) and flag outcomes (plan step B0), 2026-12-11

## Outcome

1. **Idea 6, recomputing numbers.** On 39 of the 41 papers (2 PDFs missing), the code made 639 checks: 609 consistent, 30 inconsistent (in 4 papers), and 83 found but not checkable. Four inconsistencies point to three likely errors in the papers themselves: two in Pitre et al. 2023 and one in Adam et al. 2026. The other 26 are F1 values that do not equal 2PR/(P+R) in two papers (Mostafa et al. 2026, Shahid et al. 2025); these are most likely averaged F1 values that the papers do not label as macro.
2. **A1.** 30 of the 41 run papers (73%) have open structured full text: arXiv HTML, PMC or Europe PMC JATS, or medRxiv JATS. With Crossref publisher links, which may need a subscription, the count is 32 (78%). For the 121 seed papers the shares are 57% and 70%. Both are well above the plan's 30% threshold, so Part A can go ahead.
3. **B0.** Of 217 flagged numbers, 152 (70%) still reach JP. Of 46 flagged quotes, all 41 that could be checked reach JP. Most of these values and quotes are in raster images: figures, flow charts and forest plots. A second text parser reads the same text layer as PyMuPDF, so it could not settle them. The gap is real, but a second text parser does not fit it. The flags would shrink by (a) checking quotes that stage 2 could not find instead of skipping them, (b) fuzzy quote matching, and (c) OCR or screenshot checks of figures. I recommend not starting B1 (pdfplumber) on this evidence.

## 1. Recomputing reported numbers with code (idea 6)

Script: `python3 scripts/number_recheck.py` (all papers) or `--paper Pitre` (one paper, every check printed). Output: `provenance/number-recheck.json`. Run time 71 s for 41 papers, no model, no network.

**What is checked.** Values are read from three sources. The first is the finding statements in `picost.json`, which use the extractor's wording, so an inconsistency there can be an extraction error. The second is sentences of the PDF text layer. The third is tables found by `pdf_pages.table_cells`. The checks are:
- F1 from precision and recall.
- Precision, recall, F1, accuracy, specificity and Cohen's kappa from TP, FP, FN and TN.
- k/n written next to p%. This includes a 'k (p%)' list whose parts share a denominator, either written in the sentence or the one before, or implied by at least 3 parts.
- Percentages of parts whose counts add up to the total should add up to about 100.
- Group n values against a Total column or row.

**Tolerance.** Each reported value stands for an interval of one unit in its last printed digit on each side. For example, 0.65 is read as 0.64 to 0.66, and 28.7% as 28.6 to 28.8. This covers both rounding and truncation. A recomputed value is consistent when the range it can take, given its rounded inputs, overlaps that interval. Trailing zeros of a percentage are ignored, so 84.60% is read as 84.6%. A sum of percentages may differ from 100 by one unit per part.

**Counts (39 papers read; Ko and Lal PDFs missing).**

| | Checks | Consistent | Inconsistent |
|---|---|---|---|
| Statements (`picost.json`) | 341 | 314 | 27 |
| PDF text sentences | 216 | 213 | 3 |
| PDF tables (`table_cells`) | 82 | 82 | 0 |
| **All** | **639** | **609** | **30** |

The checks came from 19 of the 39 papers. The other 20 papers had no pattern the code could recompute. Most checks were percentage checks: 482 k/n checks and 18 sum-to-100 checks, out of 639. F1 checks numbered 139. The TP/FP/FN/TN, group-n and Total-row checks found no material in these 39 PDFs. All 82 table checks come from one paper (Jiang et al. 2024 CONSORT-TM). PyMuPDF's `find_tables` did not find the P/R/F1 tables of Mostafa, Shahid, Xi and others, so those were checked only through the statements.

**Not checkable (83).** The main reasons were:
- 31 were mean (SD) over runs or folds, for example Jiang et al. 2024, page 13, "0.66 (0.03)".
- 14 were k (p%) lists with no shared denominator.
- 14 were an F1 with only one of P and R.
- 10 were k (p%) table cells without "n = N" in the header.
- 7 were stretches of table text in the text layer.
- 5 were labeled macro or weighted.
- 2 were ranges.

**Inconsistencies for JP to check** (PDF page numbers):
- **Pitre et al. 2023 (medRxiv), PDF page 8.** "Of these, 45 (28.7%) ... 75 (47.8%) ... and 37 (24.6%) at high risk of bias", out of 157 trials. Recomputed: 37/157 = 23.57%, so 23.6%. The three percentages add up to 101.1% while the counts add up to 157. The same sentence in finding F26 carries the 24.6%.
- **Pitre et al. 2023, PDF page 14 (Table 1).** "Publication year 12 (35.9%) 22 (64.7%)" (the years 2022 and 2023 for 34 reviews). Recomputed: 12/34 = 35.29%, so 35.3%. 22/34 = 64.7% is consistent. Finding F28 repeats 35.9%.
- **Adam et al. 2026 (JMIR), PDF page 4.** "GPT-5-mini achieving 91.4% (922/1006) concordance". Recomputed: 922/1006 = 91.65%. The same page also gives "91.4% (n=919)", and 919/1006 = 91.35%. So either 922 or 91.4% is likely a typo.
- **Mostafa et al. 2026, results table on PDF page 11 (findings F1 to F18 cite pages 9 to 11).** Full framework: P 0.3777, R 0.3187, reported F1 0.3231. Recomputed: 0.3457. In 13 of the 18 rows the F1 is below both P and R, for example Mistral-7B with P 0.1537, R 0.2574 and F1 0.0389. That pattern fits F1 averaged over items or classes, which the paper does not label as macro. The values in the statements match the PDF text, so these are not extraction errors.
- **Shahid et al. 2025, table on PDF page 7 (findings F9 to F18 cite pages 6 and 7).** Zero-shot: P 0.76, R 0.64, reported F1 0.65. Recomputed: 0.69. DSPy with idea, papers and class: P 0.83, R 0.62, reported F1 0.58. Recomputed: 0.71. This is the same probable cause (macro averaging). The statements match the printed table.

## 2. Plan step A1: which papers have structured full text

Script: `python3 scripts/fulltext_sources.py report --seeds` (lookup) or `show` (print the stored table). Output: `provenance/fulltext-sources.json`. 127 distinct papers took about 20 minutes, at 1 request per second per host. Only OPENALEX_API_KEY was used, loaded by `call_logger.load_env`. No e-mail address was sent.

| Source | 41 run papers | 121 seed papers | Examples (run papers) |
|---|---|---|---|
| arXiv HTML (HEAD 200 on arxiv.org/html) | 16 (39%) | 40 (33%) | Bougie et al. 2024 (arXiv 2412.10415); Goldberg et al. 2024 (2411.03417); Idahl and Ahmadi 2025 (2412.11948) |
| PMC or Europe PMC JATS (fullTextXML HEAD 200) | 7 (17%) | 24 (20%) | Adam et al. 2026 (PMC13747313); Cheng et al. 2026 (PMC13724868); Cummins et al. 2026 (Europe PMC preprint PPR1290520) |
| medRxiv or bioRxiv JATS (api.biorxiv.org lists jatsxml) | 8 (20%) | 6 (5%) | Brian et al. 2026; Chen et al. 2025 AutoReporter; Cummins et al. 2026 |
| Crossref link with XML or HTML type | 7 (17%) | 26 (21%) | Cheng et al. 2026 (SAGE full-xml); Kataoka et al. 2025 and Nyrhi et al. 2026 (Elsevier API, needs a key) |
| **Any open source (first three)** | **30 (73%)** | **69 (57%)** | |
| **Any, with Crossref links** | **32 (78%)** | **85 (70%)** | |
| None found | 9 | 36 | Abdalla et al. 2023 (MDPI: Crossref lists no HTML link, although MDPI has HTML pages); Alvarez et al. 2024 and Javaji et al. 2025 (ACL Anthology: PDF only); Hasan et al. 2024 (BMJ EBM, not open in Europe PMC); Forero et al. 2025 (JAMIA: Europe PMC lists full text but fullTextXML answered HTTP 500) |

A paper can have more than one source, so the source rows add up to more than the totals. **The result passes the plan's 30% threshold** for both sets.

Things to know before A2:
- arXiv HTML of a paper that was later published (for example Kataoka et al. 2025) is the preprint version, which can differ from the PDF in the vault.
- Elsevier and SAGE Crossref links need an API key or a subscription.
- The count for publisher HTML is probably low, because the Crossref `link` field does not list MDPI or JMIR HTML pages.

## 3. Plan step B0: what happened to each flag

Script: `python3 scripts/flag_outcomes.py`, read-only. Output: `provenance/flag-outcomes.json`. Run time 15 minutes.

The latest runs of the 41 papers carry 62 findings flagged `number_not_in_pdf_text` and 37 flagged `span_not_found`. The plan's 118 and 50 counted all 59 run folders, including repeats. Below, each flag is split into the numbers-list entries or spans that raised it: 217 numbers and 46 spans.

**number_not_in_pdf_text (217 numbers)**

| Outcome | Count | Examples (paper, finding, PDF page, value) |
|---|---|---|
| Sent to JP by numbers_check | 95 | Adam 2026 F5, p5: 28.3, 68.5 and 51.2 ("no screenshot"); Bougie 2024 F13, p15: 0.78 (Liquid did not find it); Brian 2026 F20, p12: 0.17 |
| Left for JP, no later check | 52 | All are Ying et al. 2026 in run 2026-12-05_o5-h1c-h2a, which stopped before stage 9: F1, p38, NPV 0.58 and 0.45-0.69; F2, p38, 31.2 |
| Seen on the screenshot by Liquid | 40 | Bougie 2024 F1, p10: win rates 0.77 and 0.80; Cheng 2026 F12, p66: 2.15 and 83.4 (forest plot) |
| Settled by number format (numbers_on_pages variants) | 17 | Adam 2026 F5, p5: 81.7; Brian 2026 F20, p12: "< 0.03" and 0.10 |
| Settled by table_numbers, but on another page | 7 | Koechli 2026 F6, F11 and F12: 2.0 (cited p10); numbers_check still sent these 3 to JP because it looks only at the cited page. The other 4 are Ying 2026, in the run that stopped before stage 9. |
| Failed stage 9 (Outcome slot) | 5 | Javaji 2025 F4, p25: 93.8, 696 and 98.1 (not in the statement, so numbers_check did not see them) |
| PDF not found | 1 | Lal 2025 F10 |

**span_not_found (46 spans)**

| Outcome | Count | Examples |
|---|---|---|
| Left for JP, no later check | 41 | Ying 2026 F1, p38: "Overall (Incomplete: 87.2%)"; Pitre 2023 F27, p18: "Records excluded: (n= 336)"; Chen 2025 F3, p4: "Zero-shot remained non-inferior to few-shot ..." |
| PDF not found | 5 | Ko 2026 F6, F20 and F21 |

The span result shows a gap in the pipeline. A span that stage 2 cannot find gets no stage 3 quote check (no `vision` field) and no stage 9 QUOTE item, so it goes to JP with no other evidence attached.

**Why the flagged items were not in the text layer** (checked only on the cited pages):
- **Numbers.** Of the 192 numbers that reached JP or needed Liquid, 133 are on pages where a raster image covers at least 20% of the page. For example, Ying 2026 p38 and Cheng 2026 p66 are figure pages. The other 59 are on pages without a large raster image. These could be vector-drawn figures (Bougie 2024 p10 bar chart), numbers the extractor derived, or extraction errors. I did not tell these three apart.
- **Spans, by three-word overlap with the PDF text.**
  - 14 of 41 are nearly verbatim in the text layer (70% or more of the three-word sequences match). The extractor changed a few words, so `find_quote` and `repair_quote` (90% threshold) missed them. Examples: Chen 2025 F3, p4 (96%); Liu and Shah 2023 F8, p57 (97%).
  - 27 are not in the text layer. I checked 4 of their pages. Pitre p18 (flow chart) holds 53 images and no "Records" text. Ying p38 holds 1 image and a scrambled order of labels. Jiang 2025 SPIRIT-CONSORT-TM p4 (flow chart) and Cheng 2026 p10 hold images, and the quoted words are not in the text.

**Does B0 justify a second parser?** No, not a second text parser. A real share of flags reaches JP: 70% of flagged numbers and all checkable spans. But most of it is text inside images, which pdfplumber cannot read either, or quotes the extractor reworded slightly. The changes that would cut JP's load are:
1. Run the stage 3 quote check and stage 9 on spans that stage 2 could not find, instead of skipping them.
2. Let numbers_check use `table_numbers` of all pages, not only the cited page (3 numbers in this sample).
3. For figure pages, use OCR or the existing Liquid screenshot check, which already confirmed 40 numbers.

This is drawn from page images and text-layer checks. A pdfplumber run on the 59 non-image numbers would settle the question for those few, if JP wants that.
