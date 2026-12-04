---
author: Claude (Sonnet 5.5), for JP
created: 2026-12-04
page_type: proposal
status: proposal for JP to confirm; nothing here is applied to the specs
---

# Proposed mapping of the quality-signal groups to OTEC dimensions and values (proposal for JP to confirm)

OTEC means Ontic, Theoretic, Empirical, Constructive. A search of `pipeline/skills`, `scripts`, `config`, `prompts` and `templates` for "OTEC", "ontic", "theoretic", "constructive" and the 11 value words found no definition of this mapping (audit C, row 24, 2026-12-04; I did not repeat that search). No source in the vault defines it, so the table below is my proposal. The "Dimension" and "Value" columns would be added to `Quality-signals-spec.md` only after JP confirms.

| Quality-signal group on the SRC page | Values it speaks to (proposal) | OTEC dimension (proposal) |
|---|---|---|
| Validity (construct, internal, external, statistical conclusion, reproducibility) | Rigor, Skepticism, Applicability (external validity) | Ontic (construct validity); Empirical (the rest) |
| Rigor (baselines, train/dev/test, leakage, ablation, intervals, multiple comparisons, sample size, study type) | Rigor, Skepticism | Empirical |
| Transparency (effect size, exact p-values, Prompt Engineering, TRIPOD-LLM rows) | Transparency, Clarity | Empirical |
| Integrity (ethical approval, funding, conflicts of interest, spin, AI writing) | Ethics, Skepticism, Storytelling (spin) | Constructive |
| Openness (registration, protocol, code, dataset, FAIR, live links) | Openness, Fairness (FAIR), Transparency | Constructive |
| Statistics (Statistical Accuracy) | Rigor, Skepticism | Empirical |
| No signal today | Relevance (screening score only), Efficiency (cost and time appear only as secondary EVDs), Theoretic dimension | none |

Open points for JP: whether construct validity is Ontic; whether Integrity and Openness are Constructive; whether a signal for the Theoretic dimension is wanted.
