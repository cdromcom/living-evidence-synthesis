---
page_type: proposal
created: 2026-11-28
author: Claude (Sonnet 5.5) for Jay Patel (JP)
status: approved by JP on 2026-11-28 with the revisions below; not built yet
---

# Quality Signals table (SRC): where each row's answer comes from

Rule (JP, 2026-11-28): a Quality Signals row takes its answer from the TRIPOD-LLM table or the Quality appraisal table when one of them already judges the same thing. Models are not asked again. Rows no table covers are rated by the two raters (Neon high, Opus 5.5 medium) with Sol (medium) deciding the rows where they differ. Rows made by scripts need no adjudication.

## A. Copied from the Quality appraisal table (11 rows, same value words)
| Quality Signals row (tag) | Quality appraisal row | Value change |
|---|---|---|
| Construct Validity (`appraisal/construct-validity`) | Construct validity | none (low-risk, some-concerns, high-risk) |
| Internal Validity (`appraisal/internal-validity`) | Internal validity | none |
| External Validity (`appraisal/external-validity`) | External validity | none |
| Statistical Conclusion Validity (`appraisal/statistical-rigor`) | Statistical rigor | none |
| Reproducibility (`trust/reproducibility`) | Reproducibility | none |
| Data Leakage (`rigor/data-leakage`) | Data leakage | none (addressed, partial, not-addressed, unresolved) |
| Baseline Adequacy (`rigor/baseline-adequacy`) | Baseline adequacy | none (addressed, partial, not-addressed) |
| Human-Baseline Comparability (`rigor/human-baseline`) | Human-baseline comparability | none |
| Train/Dev/Test Hygiene (`rigor/train-dev-test`) | Train/dev/test hygiene | none |
| Multiple-Comparisons Correction (`rigor/multiple-comparisons`) | Multiple-comparisons correction | none |
| Sample Size Justification (`rigor/statistical-power`, renamed from Statistical Power) | Sample size justification | none; one LLM check only that some justification for the sample size used is given (a power analysis counts, so does a stated rule or constraint) |

## B. Copied from the TRIPOD-LLM table (JP, 2026-11-28: values are shown unchanged)
A Quality Signals row shows exactly the TRIPOD-LLM value (fully, partial, not-reported, not-applicable). No conversion to disclosed or addressed, so Registration and Protocol need no "partial" rule.
| Quality Signals row (tag) | TRIPOD-LLM item |
|---|---|
| Ethical Approval (`integrity/ethical-approval`) | 13 |
| Funding Disclosure (`integrity/funding-disclosure`) | 14a |
| Conflicts of Interest (`integrity/coi-disclosure`) | 14b |
| Registration (`top/study-registration`) | 14d |
| Protocol (`top/study-protocol`) | 14c |
| Code Check (`top/code-check`) | 14f |
| Dataset check (`top/repository-check`) | 14e |
| Prompt Engineering (`rigor/prompt-engineering`) | 9a and 6c, three levels (below) |

**Prompt Engineering levels, made by a rule from the two TRIPOD values (no model):** Extensive when 9a and 6c are both fully; None when both are not-reported; Some otherwise. Labels: None, Some, Extensive. JP wrote (0), (2), (3); I used the labels and leave numbering open.

**Code Check and Dataset check have separate rows beside the TRIPOD row:** (1) the FAIRness value (Code Quality, Data Quality, section D); (2) a live-link row from the script: the link in the paper is opened and must answer, the repository must not be empty. The same live-link check runs for Registration and Protocol (registry record opened: OSF, ClinicalTrials.gov, PROSPERO). Further FAIR services to add if they have an API (not yet looked up): Software Heritage and Zenodo for code, DataCite and re3data for data.

## C. Rated by the two raters only (8 rows; neither table covers them)
Ablation Experiment(s), Uncertainty Intervals (renamed from Confidence Intervals; covers confidence, prediction and credibility intervals), Chance-Corrected Metrics, Effect size, Exact p-values, Hype/spin, Sample-Size Estimation (a calculation done before the study; different from Sample Size Justification, which only asks whether the paper justifies the sample it used), Study Type. Sol decides where Neon and Opus differ.

## D. Made by scripts (no model, no adjudication)
| Row | Script |
|---|---|
| Code Quality (`top/code-quality-fair`) | howfairis through `provenance/` |
| Data Quality (`top/data-quality-fair`) | FAIR-Checker through `provenance/` |
| Statistical Accuracy (`forensic/statistic-accuracy`) | `stat_checks.py`, `stat_checks_more.py` |
| AI Writing Check (`integrity/ai-writing-check`) | Pangram, only on JP's command |
| Code and data link checks, registry lookups (OSF, ClinicalTrials.gov, PROSPERO), funding and affiliation facts | `provenance/run_provenance.py` |
| appraisal/overall (counts of low, medium and high) | counted from the Quality appraisal rows |
| tripod-llm/compliance and tripod-llm/proportion | counted from the TRIPOD-LLM rows |

## Dropped
`top/code-transparency` and `top/data-transparency` are not in the new table (JP: drop or archive them).

## Raters
The 11 appraisal rows and their Quality Signals rows are rated by the strongest models at high effort or above. Config today: Neon high, Opus 5.5 medium, Sol (adjudicator) medium.

## Open question for JP
Raise Opus 5.5 and the Sol adjudicator to high (or xhigh if the provider offers it) for the appraisal rows only? Cost is not measured; the earlier three-rater high setting was $1.5 to $1.8 per paper.

## Effect on the qs stage if approved
The raters would still rate the 11 appraisal rows (section A), the 40 TRIPOD-LLM rows, and the 8 rows in section C. They would stop rating the 8 rows in section B, because TRIPOD already answers them. The non-TRIPOD request falls from 27 rows to 19. Cost change: not measured.
