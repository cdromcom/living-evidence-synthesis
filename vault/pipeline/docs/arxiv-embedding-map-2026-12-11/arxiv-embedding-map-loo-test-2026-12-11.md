> AI disclosure. Model: Claude Opus 5.5 (claude-opus-5-5), in Claude Code. Date: 2026-12-11. Prompt (JP): use AnchorMap and contrast it with ordinary clustering; cluster the local Kaggle arXiv snapshot with the Yuan embedding model; use the 120+ seed papers in the open-data and closed-data folders (titles and abstracts) and their task folders instead of averaging them; run a leave-one-out test; 6.5 hours. Output: this report, the figures, candidates_yuan.csv and the JSON results in this folder; scripts in pipeline/scripts/arxiv_map/. All numbers below come from those files.

# arXiv embedding map and leave-one-out test of the seed corpus (2026-12-11)

## Outcome

1. **Yuan, used with one average per task folder (method C), worked best.** The test hid each of the 46 seeds that are on arXiv and tried to find it again among 3.27 million records, using the other seeds. Yuan ranked 25 of the 46 (54%) in the top 100 of that seed's list and 39 (85%) in the top 500. The median rank was 95.
2. **Averaging all 121 seeds into one point (method A) was the worst way to use them.** With Yuan, it put 9 of 46 hidden seeds in the top 100 and had a median rank of 229. The task folders matter.
3. **Yuan cannot embed all of arXiv on this laptop.** It ran at 4.5 abstracts per second in a 2,000-abstract benchmark and 6.4 per second on the pool, so 3.27 million would take about a week. I used two stages instead:
   - **Stage 1, all 3.27 million records:** a fast static embedding model plus BM25 keeps 20,000 candidates. This stage lost 1 of the 46 hidden seeds.
   - **Stage 2, those 20,000:** Yuan re-ranks them.
4. **AnchorMap draws a more faithful map than UMAP, but neither its clusters nor UMAP's recover your task folders.**
   - On the Yuan vectors, AnchorMap kept 31% of each point's 10 nearest neighbours, against 15% for UMAP. Its distance correlation with the original data was 0.59, against 0.35 for UMAP.
   - Both clustering methods put the H1 and H2 seeds into one cluster of about 40 seeds, labeled "clinical trial systematic reviews". They also merged most M4 seeds with E3 and M2 seeds into one "peer review" cluster.
   - Unsupervised clusters therefore follow broad topic. Assigning candidates through the task folders is what separates the tasks.
5. **There is a candidate list for review:** 958 arXiv papers, up to 100 per task, ranked by Yuan with method C. Of these, 524 were not returned by the version 3 arXiv Boolean query run on this snapshot on 2026-12-02. Only 35 of those 524 are from before 2023, the Boolean query's start date, so most of the gap is papers the query's terms did not match.

The "ordinary" method you were trying to name is **UMAP**. People usually follow it with **HDBSCAN** clustering, which is the BERTopic pipeline. AnchorMap is a map-drawing method like UMAP and t-SNE, not a clustering method, so I compared it against UMAP for the maps and against UMAP 5-D plus HDBSCAN for the clusters.

## What was used

**arXiv snapshot.** The file is `pipeline/screening/arxiv-metadata-oai-snapshot.json` (5.7 GB, file date 2026-11-28):
- 3,269,967 records, all with an abstract. The median abstract is 145 words, and 95% are 255 words or fewer.
- First versions run from 1986 to 2026. There are 347,087 records from 2026 and 284,162 from 2025.
- Largest archives: cs (863,060), math (622,857), cond-mat (360,706), astro-ph (347,458).
- Full profile: `snapshot_profile.json`.

**Seeds.** The 121 papers in `config/seed_corpus_2026-12-08.json`: 57 open-data and 39 closed-data papers from `sysrev/dgraph/source/pdfs/off-shoot-papers`, and 25 from `seed-papers`.
- Tasks: H2 24, M4 23, H1 16, M1 12, E3 11, E4 10, M3 9, M2 7, E1 5, unlabeled 4. The unlabeled papers were treated as a tenth group.
- Abstract sources, in order of preference:
  - arXiv snapshot, matched by exact title: 46 seeds.
  - OpenAlex, title word overlap of 0.9 or more: 59 seeds.
  - The abstract printed in the PDF, stored on 2026-12-08: 16 seeds.
- I replaced stored abstracts because several were wrong. For example, the stored abstract for Bianchi et al. 2025 (E3) was the caption of Figure 1. The arXiv abstract is now used.
- Text embedded for every paper: title, then ". ", then abstract.

**Models.**

| Role | Model | Where it ran | Speed measured |
|---|---|---|---|
| Stage 1 dense | static-retrieval-mrl-en-v1 (512 dimensions) | CPU | about 5,400 per second (3.27 million in 10 min) |
| Stage 1 lexical | BM25 (k1 1.2, b 0.75, English stop words) | CPU | 2.5 min for all records and 121 seeds |
| Stage 2 | Yuan-embedding-2.0-en (Qwen3-Embedding-0.6B tuned for retrieval), 256 tokens | GPU (MPS) | 24,397 records in 63 min |
| Stage 2 | SPECTER2 base with the proximity adapter, 512 tokens | GPU (MPS) | 24,397 records in 14 min |

I also ran Yuan with a task instruction on the seed side, listed as yuan-instr in the tables.

## The leave-one-out test

For each of the 46 seeds that are on arXiv: hide it, score every record from the other seeds, and find the hidden seed's position. The other seeds' own records, and copies of them (static cosine of 0.95 or more), are removed from every list. 46 seeds were found, so 1 seed equals 2.2 percentage points, and differences of one or two seeds are within chance.

Ways of using the seeds:
- **A. One global average** of all seeds. This is the approach you ruled out, kept here as the baseline.
- **B. Closest single seed.** Each record gets its highest similarity to any seed. Tasks are not used.
- **C. Task averages.** One average per task folder, and each record is scored by its best task.
- **D. Task quotas.** One list per task, ranked by the closest seed in that task. The lists are merged in turn, one record per task per turn.

### Stage 1: all 3,269,967 records

Share of the 46 hidden seeds within the top K, and the median rank (from `stage1_results.json`):

| Method and system | top 100 | top 500 | top 2,000 | top 20,000 | median rank |
|---|---|---|---|---|---|
| A, static | 0.15 | 0.26 | 0.52 | 0.78 | 1,703 |
| A, BM25 | 0.33 | 0.59 | 0.74 | 0.96 | 294 |
| B, static + BM25 | 0.37 | 0.63 | 0.87 | 0.98 | 263 |
| C, static + BM25 | 0.41 | 0.74 | 0.87 | 0.96 | 154 |
| **D, static + BM25 (used to build the pool)** | 0.43 | 0.67 | 0.85 | **0.98** | 206 |

Method D with static plus BM25 built the pool. Its recall at 20,000 (0.98, 45 of 46) ties with B (BM25, and static plus BM25) and C (BM25). I chose D because its quotas give every task, including small ones like E1 and M3, a share of the 20,000. The one it lost was Huntington-Klein and Murray 2026, "Do LLMs act as repositories of causal knowledge" (E4). The pool, made of every hidden seed's own list plus the list built from all seeds, has 24,397 records.

### Stage 2: end to end, the hidden seed ranked within its own 20,000

From `stage2_results.json`, test1_end_to_end. A seed lost in stage 1 counts as a miss.

| System | Method | top 10 | top 100 | top 500 | top 2,000 | median rank |
|---|---|---|---|---|---|---|
| static (stage 1 only) | C | 0.11 | 0.39 | 0.67 | 0.78 | 194 |
| Yuan | A | 0.07 | 0.20 | 0.70 | 0.87 | 229 |
| Yuan | B | 0.13 | 0.41 | 0.87 | 0.96 | 162 |
| **Yuan** | **C** | 0.15 | **0.54** | 0.85 | 0.94 | **95** |
| Yuan | D | 0.07 | 0.41 | 0.87 | 0.96 | 160 |
| Yuan + BM25 | C | 0.17 | 0.54 | 0.87 | 0.94 | 93 |
| Yuan, task instruction | C | 0.22 | 0.52 | 0.89 | 0.94 | 84 |
| SPECTER2 | C | 0.20 | 0.41 | 0.80 | 0.98 | 140 |
| SPECTER2 + BM25 | C | 0.26 | 0.48 | 0.80 | 0.94 | 120 |
| Yuan + SPECTER2 + BM25 | C | 0.24 | 0.57 | 0.87 | 0.96 | 99 |

Reading of this table:
- **Yuan beats the static model and SPECTER2 at the top of the list.** With method C, Yuan found 25 of 46 in the top 100. SPECTER2 found 19 and the static model 18.
- **Adding BM25 or SPECTER2 to Yuan changes the top 100 by at most two seeds.** Yuan alone found 25, Yuan + BM25 found 25, Yuan + SPECTER2 found 23 and all three found 26. That is within chance, so plain Yuan with method C is the simpler choice.
- **Method C beats D at the top 100 (25 against 19 seeds), but D does slightly better at 2,000 (44 against 43).** D's turn-taking pushes records from large tasks down the list.

Per task, Yuan method C. Each entry is seeds found in the top 100 / found in the top 500 / hidden seeds in that task:
- E1 3/3/4, E3 5/8/8, E4 0/1/4, H1 3/3/3, H2 0/0/1, M1 5/9/9, M2 0/4/4, M3 0/0/1, M4 9/11/12.

Examples:
- **Found near the top.** He et al. 2025 (H1) ranked 3rd, Wu et al. 2026 NovBench (E1) 3rd, Hu et al. 2025 REPRO-Bench (M1) 3rd, and Xi et al. 2025 FLAWS (E3) 7th.
- **Missed.** Yin and Wang 2025, span-level detection of AI-generated scientific text (M3), ranked 4,571st. Lal et al. 2025 MuSciClaims (E4) ranked 2,136th.
- **E4 is the weak task.** None of its 4 arXiv seeds made the top 100. The E4 seeds range from causal knowledge to multimodal claims to SciFact, so their average does not stand for any one of them.
- **M2's 4 seeds all made the top 500 but none the top 100.** M2 overlaps heavily with M4 (peer review).

**Second test: re-ranking all 121 seeds.** This test also covers the 75 seeds that are not on arXiv. Each hidden seed's vector was added to the 20,000-record list and ranked; results are in test2_reranking. Yuan with method C put 50% in the top 100. By folder, open-data seeds reached 54% (57 seeds) and closed-data seeds 41% (39 seeds). The pool was built with all seeds, so this test flatters every model a little and is useful only for comparing models with each other.

## AnchorMap against UMAP

### Candidate map

The points are the 20,000 candidates plus the 121 seeds, using Yuan vectors (`maps_yuan.json`). Colour shows the task of each point's closest seed. Figures: `map_yuan_tasks.png` and `map_yuan_clusters.png`.

| Check | AnchorMap | UMAP |
|---|---|---|
| Time | 11 s | 17 s |
| Share of each point's 10 nearest neighbours kept | 0.31 | 0.15 |
| Spearman, pairwise distances, data against map (3,000 points) | 0.59 | 0.35 |
| Spearman, distances between task centres | 0.65 | 0.61 |
| Seed silhouette by task, on the map (the original 1,024 dimensions give 0.09) | 0.08 | 0.06 |

The static vectors (`maps_static.json`) show the same pattern. AnchorMap kept 0.26 of neighbours against UMAP's 0.10, with distance correlations of 0.46 against 0.41.

**Clusters.** min_cluster_size is 60 in all three runs.

| Pipeline | clusters | share not in any cluster | NMI with task assignment | share of a task's seeds in that task's main cluster |
|---|---|---|---|---|
| UMAP to 5-D, then HDBSCAN (ordinary) | 52 | 0.35 | 0.29 | 0.50 |
| HDBSCAN on the AnchorMap 2-D map | 2 | 0.00 | 0.01 | 0.97 |
| HDBSCAN on the AnchorMap 2-D map, leaf selection | 49 | 0.63 | 0.33 | 0.48 |

HDBSCAN on the AnchorMap map, at default settings, finds two clusters. Its 0.97 "same cluster" share is high only because nearly everything sits in one cluster. With leaf selection, which keeps the smallest stable clusters, it behaves much like the ordinary pipeline.

The clusters holding the most seeds are the same in both pipelines (`clusters_yuan.csv`):
- **Clinical trials.** "clinical trial systematic reviews trials": 278 papers with 40 seeds (AnchorMap leaf), 335 papers with 40 seeds (UMAP). In both pipelines the seeds are 22 H2 and 15 H1, plus 3 from other tasks.
- **Peer review.** "peer review reviews reviewers": 191 papers with 31 seeds (AnchorMap leaf), 351 papers with 33 seeds (UMAP). The seeds are 21 to 22 M4, 5 to 6 E3 and 3 M2, plus 2 others. Seed counts per task come from maps_yuan_coords.npz in the cache folder.
- **Smaller, clean clusters:** plagiarism detection (M3, 97% one task), causal discovery (E4) and AI-text detection (M3).

### Whole-snapshot map

`snapshot_map.png` shows 298,086 random records plus the candidates and seeds, using static vectors. AnchorMap took 123 s and UMAP 278 s. Their distance correlations were 0.57 and 0.56. In both maps the seeds and candidates sit at the computer-science edge, away from math and physics.

## Candidate list for review

`candidates_yuan.csv` lists up to 100 per task among the 20,000 stage-1 candidates, ranked by Yuan cosine to the task's average seed vector (method C). Each record appears once, under the task where it ranks highest, so E3 has 80 and M4 has 78. The closest seed is also listed.
- Columns include the arXiv link, the closest seed and `in_v3_boolean_hits`.
- 434 of the 958 records were also returned by the version 3 Boolean query on this snapshot.
- Examples:
  - H2 rank 1: 2512.01452, "Automated Risk-of-Bias Assessment of Randomized Controlled Trials: A First Look at a GEPA-trained..." (cosine 0.92).
  - H2 rank 2: 2411.18831, "Measuring Risk of Bias in Biomedical Reports: The RoBBR Benchmark" (0.91).
  - E1 rank 1: 2508.10795, "Beyond 'Not Novel Enough': Enriching Scholarly Critique with LLM-Assisted Feedback" (0.92).

Nothing has been screened. Per the standing rule, Sonnet 5.5 screens, and the list stays out of the vault until you review it.

## Timing (timing.log)

| Step | Start | End | Duration |
|---|---|---|---|
| Snapshot profile and seed title match | 04:30 | 04:33 | 144 s |
| Static embedding, 3,269,967 records | 04:51 | 05:01 | 10 min |
| BM25 | 05:01 | 05:04 | 2.5 min |
| Stage 1 leave-one-out and pool | 05:04 | 05:08 | 4 min |
| Snapshot map (AnchorMap and UMAP) | 05:11 | 05:19 | 7 min |
| Yuan on the pool | 05:08 | 06:10 | 63 min |
| SPECTER2 on the pool | 06:10 | 06:24 | 14 min |
| Stage 2 test and maps, static vectors | 05:08 | 05:10 | about 2 min |
| Stage 2 tests and maps, Yuan and SPECTER2 | 06:11 | 06:25 | under 2 min each |

## Limits and what was not checked

- **Small test set.** Only 46 of the 121 seeds are on arXiv under the same title, so every recall figure rests on 46 targets. H2 and M3 have one target each.
- **Seeds under different titles.** A seed on arXiv under a different title counts as "not on arXiv". If it is in the snapshot, its record competes with the hidden seed, which makes the results slightly pessimistic. The 0.95 static-cosine copy rule catches only near-identical records.
- **Abstract quality.** The 16 seeds with printed-PDF abstracts were not checked by hand.
- **Stage 1 ceiling.** Stage 1 limits everything after it. A seed that the static model and BM25 miss (1 of 46 here) cannot be recovered by Yuan.
- **AnchorMap environment.** AnchorMap 0.1.1 has no build for Python 3.14, and the build pip made from source crashed. The maps ran in a separate Python 3.13 environment (`~/.cache/lives-bench/venv-map`).
- **Truncation.** Yuan saw 256 tokens per record, about 190 words, so the ends of long abstracts were cut.
- **Ties favour the target.** When scores tie, the hidden seed gets the best rank among the tied records, which slightly favours it.
- **Candidate list not checked.** I did not read through the candidate list beyond the examples above.

## Scripts (pipeline/scripts/arxiv_map/)

- `profile_snapshot.py`
- `seed_texts.py`
- `embed_static.py`
- `bm25_seed_scores.py`
- `loo.py`, shared by the tests
- `stage1.py`
- `embed_pool.py`
- `stage2.py`
- `ensemble.py`
- `maps.py`, run with the Python 3.13 environment
- `snapshot_map.py`, run with the Python 3.13 environment
- `candidates.py`
- `run_chain.sh`, which runs the steps in order

Large arrays stay in `~/.cache/lives-bench/arxiv_map/`, 4.7 GB in all. That includes the static vectors (3.3 GB) and the BM25 seed scores (0.8 GB).
