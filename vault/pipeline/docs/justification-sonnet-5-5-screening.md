# AI disclosure

| Item | Detail |
| --- | --- |
| Model name | Claude Sonnet 5.5 (Anthropic) |
| Model ID | `claude-sonnet-5-5` |
| Version | Sonnet 5.5, as served by the Anthropic API on the date of access; no finer version string is exposed |
| Interface | Claude Code (command-line tool), session `018V3GVoeJtxS7ohnR3WQZHq` |
| Date of access | 2026-12-08 |
| What the AI did | Wrote this file from the embedding benchmark results. |
| Use of the output | JP (the first author) read and accepted the file. Facts and numbers come from the pipeline's own logs and files in this repository. |
| Limits | Cost figures are estimates from token counts, not invoices. Text written later by the AI in this file was not checked line by line by a second reader. |

User prompt:

> use the results (write it up briefly) of this embedding benchmarking experiment to justify in writing the use of Sonnet 5.5 to screen papers. We'll take a special .md in a gh repo folder for future use. But using EmbeddingGemma2 instead of Gemini Embedding 2. I don't think the API version is that much better. For the weekly comparison, turn it on. I fixed the .env. Delete the newly downloaded embedding models (not EmbeddingGemma 2, though) if they are not better. Were the smaller SPECTER models closer to Sonnet 5.5?

---


> **Replaced (2026-12-19).** Sonnet 5.5 no longer screens. From 2026-12-17 Haiku 5.5 decided, with an Opus 5.5 second opinion from 2026-12-19; since 2026-12-21 Sonnet 5.6 decides and Opus 5.6 gives a second opinion on every include and maybe from every source; see `pipeline/skills/Skill.md`, "Screening candidate papers: current process". This file is kept as the record of the earlier choice.

# Why Sonnet 5.5 screens every candidate paper (and embeddings do not)

Written 2026-12-08 for future reference (JP, OASISlab). Decision: every candidate record in the weekly update is read by Sonnet 5.5 (batch interface). A local embedding score (EmbeddingGemma 2) is stored beside Sonnet's answer for comparison only. It never skips or changes a decision.

## The question

Sonnet 5.5 reads about 1,300 new records a week and excludes about 91 percent of them. Each record costs about 0.0045 USD, so a week costs a few dollars. Could a free embedding score (how close a paper's title and abstract are to our seed papers) skip the clearly irrelevant records and save that money without losing papers we want?

## What we tested

- 121 seed papers (25 seed-papers, 57 open-data, 39 closed-data PDFs of the vault) as the reference set. File: `config/seed_corpus_2026-12-08.json`.
- 4,934 records from Zenodo, OpenReview, OpenAlex, SSRN, PubMed and other sources, each with its stored Sonnet 5.5 decision; 639 were include or maybe (relevance 1 to 3). Zenodo negatives were sampled at one third and weighted back.
- 10 embedding models: Gemini Embedding 2 and Gemini embedding-001 and OpenAI text-embedding-3-large (API); EmbeddingGemma 2, harrier-oss-v1-0.6b, Qwen3-Embedding-0.6B, BGE-M3, SciNCL, SPECTER2 base and SPECTER3-base (local). SPECTER3-large was started and stopped (over 1.4 seconds per text with the Mac's swap nearly full), so it has no results.
- Two scores per model: the highest similarity to any seed paper, and a logistic regression trained on the stored Sonnet decisions (5-fold cross-validation).
- Target: keep 99 percent of the include and maybe records while skipping at least 50 percent of all records.

## Result

Share of records that could skip Sonnet when 99 percent of include and maybe records are kept:

| Model | Highest similarity to any seed | Trained regression |
| --- | --- | --- |
| Gemini Embedding 2 (API) | 5% | 45% |
| EmbeddingGemma 2 (local) | 3% | 42% |
| OpenAI text-embedding-3-large (API) | 4% | 41% |
| SPECTER3-base (local) | 3% | 38% |
| harrier-oss-v1-0.6b | 3% | 35% |
| Qwen3-Embedding-0.6B | 4% | 34% |
| BGE-M3 | 1% | 32% |
| SciNCL | 2% | 31% |
| SPECTER2 base (no adapter) | 1% | 26% |

- No model reaches 50 percent skip at 99 percent recall. The best (Gemini Embedding 2 with the regression) skips 45 percent.
- The simple seed-similarity rule skips only 1 to 5 percent, because many irrelevant papers in this field (other language-model papers) look much like the seeds.
- The regression result depends on mixing sources: when Zenodo was held out of training, recall fell to 88 to 96 percent, so some wanted papers would have been lost.
- A larger seed set did not help: the old 25 seeds skipped 3.2 percent and all 121 skipped 3 percent (EmbeddingGemma 2, simple rule, 99 percent recall).
- Local EmbeddingGemma 2 was close to the API models (42 against 45 percent), so the weekly comparison uses it, at no cost.

## Why this supports Sonnet 5.5

1. The cheaper method does not meet the recall requirement. At the recall we need (99 percent), the best embedding rule saves under half of the reading and loses wanted papers on a new source. A missed paper is never seen again, so recall comes before savings.
2. The saving is small. Skipping 8 percent of 1,300 records saves about 0.47 USD a week.
3. Sonnet reads the whole title and abstract against the eligibility rule (an AI system that evaluates research outputs, compared with humans or a benchmark). An embedding only measures topical closeness, and the irrelevant papers in this field are topically close.

## What this does not show

- The stored Sonnet decisions were used as the labels, so this test shows that embeddings cannot reproduce Sonnet's decisions cheaply. It does not show that Sonnet's decisions are correct. For Sonnet's accuracy against human labels see `LOG-Screening.md` (Sonnet 5.5 against JP's Elicit labels) and JP's rating columns in the screening sheet.
- 639 positives is a small set, and sources with under 10 positives (SSRN, PubMed) give unreliable per-source numbers.
- 7 of the 121 seed PDFs have no abstract in their first two pages and were embedded by title only.
- Cost figures for the API runs are estimates from token counts, not billing.

## Where the weekly comparison is recorded

Since 2026-12-08 the weekly run sets `LIVES_EMBED_COMPARE=1` with `LIVES_EMBED_MODEL=gemma`. Each screened record gets a note in the "JP: note" column (score, would keep or would skip) and `log.txt` gets a 2x2 count of Sonnet include/maybe and exclude against embedding would-skip and would-keep. That count will show whether the embedding agrees with Sonnet on new weekly data.

Files: `scripts/embed_compare_score.py`, `config/embed_compare_models.json`, `config/embed_compare_lr_gemma.npz`; analysis tables outside the repo in `~/.cache/lives-bench/prefilter/results_all.txt`.
