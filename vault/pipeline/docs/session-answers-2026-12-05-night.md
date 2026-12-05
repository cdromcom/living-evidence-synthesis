# Answers, 2026-12-05 (night): caching smoke test, API accounts, workflow document, hackathon sheet, unlabelled papers, groups

## 00000. PR 100 merged, Pangram for open-data only, readiness before the restart (latest)
- PR 100 is merged.
- Pangram ($25): qs_export.py now runs Pangram only for open-data papers; others get a "not run" row. config/pangram_priority.csv orders the 54 open-data papers: 31 with a preprint-server or review-site stamp first, then 23 others. "Lower-tier venue" is not defined anywhere, so I used the preprint stamp as the guess; edit the CSV if you mean something else.
- Batch 1 is prepared but not run: config/batch1-proposed-2026-12-05.txt (E1 Mostafa, E3 Brian, H1 Chen, M1 Nguyen, M4 Li). Dry run: expected $11.61 for every stage, worst case $15.85, cap $15. Extraction alone is expected at $2.13 (Neon), $1.86 recheck (Sol), $1.33 adjudicate (Sonnet); draft, checks and quality ratings are rough, unmeasured numbers.
- Not verified on real papers: PIRD-OT extraction output, find_supp_mat.py, caching savings in a real run, the new stop messages. The first real batch tests all of these.
- selftest 232 passed. Log.md and Skill-controls.md are updated. A background dataset-check rerun is still running; a restart stops it (it only rebuilds a scratch file).

## 0000. Are the balances enough, and how many papers with supplementary material? (latest)
- Short answer: enough for a first batch of 5 and for about 20 to 30 papers in total. Claude (about $31) runs out first. Google and OpenAI cover all 54 papers.
- Basis: the three most recent real runs with the older procedure (2026-11-26_batch05, 2026-11-27_batch02 and batch04, in pipeline/runs). The manifests record $2.2 to $2.5 spent per paper in batch mode for every stage counted by the cap. The call logs split the list-price cost per paper as Google $3.0, OpenAI $0.8 to $1.3, Anthropic $0.5 to $4.2 (the $4.2 run included Opus ratings and failure analysis). Batch mode halves list price. These runs did not use PIRD-OT, Neon extraction in its present form, caching or supplementary files, so the figures are a guide, not a measurement.
- Planning estimate per paper in batch mode (my estimate, not measured): Google $1.5 to 3, OpenAI $0.7 to 1.3, Anthropic $0.8 to 1.5, total about $3 to 5.5 with supplementary files.
- Papers each balance covers: Anthropic $31 gives about 20 to 40; OpenAI $81.70 gives about 60 to 110; Google's $100 monthly cap gives about 35 to 65. So all 54 papers need a Claude top-up of about $30 to $60, depending on the measured cost.
- Paid helpers outside the cap (Pangram, Perplexity, Liquid) use their own accounts and are cents per paper.
- Next step: run batch 1 of 5 papers (cap $15) and read the real spend per provider from the manifest, then recompute. Balances were not checked live; the figures above are the ones you gave.

## 000. Closed-data PDFs sorted by task type too (latest)
- off-shoot-papers/closed-data now has one folder per task type, each Supplementary folder beside its paper: E3 4, E4 1, H1 4, H2 10, M1 2, M2 4, M3 7, M4 6, and 1 in closed-data/unlabeled (Collins and Raman 2026, a literature review framework, not research evaluation). That is 39 PDFs.
- Labels come from the hackathon Papers tab where the paper is listed, otherwise from the title. Check these five: Huang 2025 PaperEval (M2), Jayaram 2026 Google Paper Assistant (M4), Liu 2024 Miscitations (E3), Zhang 2026 FalsiCite (E3), Rajtmajer 2026 replicability (M1). pdf_dirs.py reads closed-data task folders (38 PDFs found; the unlabeled one is skipped).
- The dataset-check rerun was restarted so it sees the new folders. Not committed or pushed.

## 00. PDFs sorted by task type in seed-papers and open-data (latest)
- Done: seed-papers (25 PDFs) and off-shoot-papers/open-data (54 PDFs) now have one folder per task type, with each Supplementary folder beside its paper. open-data/unlabeled holds Butters, He and Nazarovets (ignored in Stage II). The papers-by-task symlink folder is deleted.
- seed-papers counts: E1 2, E3 4, E4 2, H1 3, H2 5, M2 1, M4 8. I assigned these from titles; please check Akyon (H2), Huntington-Klein (E4), Liu and Shah (M4), Lou (M4), Xu (E3).
- Scripts: new scripts/pdf_dirs.py; 12 scripts patched to read the task folders; selftest 232 passed.
- My mistake: a test call of seed_dataset_checks.py with --help emptied its results.json and summary.csv in ~/.cache/lives-bench/screening/seed_dataset/. A full rerun (118 PDFs) is running in the background; by_report.csv was not touched.
- Not committed or pushed.


## 0. Cap, Pangram, stop messages, failed papers, groups (latest first)
- cap_usd raised from 12.0 to 15.0 in config/pipeline.json (JP). Paid helpers not counted in spent_usd stay outside the cap: Pangram, question merge, question tiers, link reasons, caption verify, Liquid image scores, the decision-model calls of the draft check and verification, write_src.py.
- Pangram already ran automatically in the quality signals export, once per paper. Skill-controls.md said it needed approval per batch; it now says it runs automatically.
- node_review stop message: it named apply_node_edits.py, which does not exist. It now gives five steps: open the Drafts tab or node_name_review.tsv, fill approve or disapprove and your wording, run node_review.py apply RUN FILE.tsv, check with node_review.py status RUN, then lives_run.py --resume RUN --approve node_review.
- link_review.py is not broken. Its stop message was unclear. It now gives two routes: link_review.py review RUN in the terminal (Enter keeps, r removes, c changes target, q saves and stops), or fill the three yellow columns of the Links (review) tab and run link_review.py apply RUN SOURCE. Then lives_run.py --resume RUN --approve link_review (refused until every flagged link has a decision).
- Failed paper on resume: a paper that fails a stage gets a failed note in the manifest, and every later stage and every resume skips it. A resume does not retry it. Two or more failed papers stop the run. To retry, start a new run with only that paper. A paper stopped as "needs JP" (output cut off after every retry) is not counted as failed. A comment in the code claimed the opposite; it is corrected.
- Groups: Ethics ignored; a second M1 Replication group makes 10 groups on 9 task types (needs JP's confirmation). The 3 unlabeled papers (Butters, He, Nazarovets) are left out of Stage II, leaving 54 papers. Thelwall and Yaghi and Yang et al. were moved to M2 (two papers).
- Folders by task: ~/living-synthesis/hackathon/papers-by-task/ (symlinks; E3 also has a weave-in-from-review-generation subfolder with Rao 2026 and Zubeldia 2026).
- selftest: 232 passed, 0 failed. Not committed or pushed yet.


## 1. Caching smoke test: it works
- Two real requests to claude-sonnet-5-5 with a shared 1.5k-token system prompt (a few cents).
- Standard mode: both requests read 1,771 cached tokens, no error. The cache was already warm from an aborted attempt a minute earlier.
- Batch mode (msgbatch_011mBRQh8MVjBnA5tpt8NYgX, done in 123 s): one request wrote 1,559 tokens to the cache and the other read 1,559.
- So Anthropic accepts the request shape in standard and batch mode.
- Not tested: Gemini and OpenAI caching (automatic; the runner only records counts), and hit rates with real prompts, PDFs and many requests.

## 2. Which API accounts: "OASISlab or Jay"
I cannot tell. The run uses one keys file, /Users/ppatel/.config/lives-ai-raters/.env. The key names (for example ANTHROPIC_API_KEY) do not say whose account or billing they belong to, and I made no account calls. Check each provider's billing page before loading balances.

Providers a run needs (from models.json and the workflow document):
- Google Gemini: extraction (Gemini 4 Neon). GEMINI_API_KEY.
- OpenAI: recheck, quote check, drafting, adjudication (GPT-6.2 Sol). OPENAI_API_KEY.
- Anthropic: Sonnet 5.5 (adjudicate), Opus 5.5 (rater). ANTHROPIC_API_KEY.
- Perplexity, Liquid, Baseten: decision models. PERPLEXITY_API_KEY, LIQUID_API_KEY, BASETEN_API_KEY. The run refuses to start without these three.
- Pangram (AI-writing check) and OpenAlex (provenance lookups).
"OASIS Lab" appears in the repo only as a Zotero group library and a GitHub organization.

## 3. Workflow document (no surprises)
File: /Users/ppatel/living-synthesis/pipeline/docs/workflow-extraction-ratings-verification-2026-12-05.md (336 lines; PR #100, open). It covers one batch of 5 papers, stage by stage: who does each step (human, script, or which model and provider), the five stops for a person with exact commands, the quality-ratings split, cost caps, caching, failure behaviour, providers and key names, a table "Where JP works", and 16 items not confirmed from the code. A subagent wrote it from the code and config and made no calls. I read its headings, summary, providers and "Where JP works" sections, not every line.

Main points:
- The run exits and spends nothing while it waits at any of five human stops: question merges, question tiers, node review, link review, content verification. Nothing can run unattended through to quality ratings tonight; a batch runs until the first stop.
- A new batch is refused until earlier batches are marked reviewed (lives_run.py --mark-reviewed RUN). My dry-run folders do not match the blocking pattern (checked by name).
- Quality ratings: 18 signals and 40 TRIPOD-LLM rows are rated by Neon and Opus (medium effort), with Sol adjudicating differences. 8 more signals are derived by code. Skill-controls.md says 67 signals; the code has 66.
- Surprises the agent found:
  - Several paid helpers are outside the $12 cap: question-merge judgement, question tiers, link reasons, caption verify, Pangram, decision-model calls in drafting and verify, write_src.py.
  - Pangram runs automatically when its key is set, although the skill says it needs the Human Expert's approval per batch.
  - A dry run sends one small probe call to Liquid.
  - The node-review stop message names apply_node_edits.py, which does not exist. The working command is node_review.py apply.
  - Only link_review.py apply can read a Google Sheet; node, content and merge decisions need a TSV or a command.
  - A resume appears to skip a paper already marked failed.

## 4. Hackathon sheet updated
Sheet: https://docs.google.com/spreadsheets/d/1MGfw3A5-yjIGBl-WnWq6xBuR9cdokM8o2IpnqNR9Y_s/edit
- Start here: 50 minutes of synthesis, 10 minutes of group share-back. Timetable: 0 to 10 min skim, 10 to 40 min read and merge, 40 to 50 min write the summary, 50 to 60 min share-back (about 1 minute per group). Welcome, demo and sign-up happen before the clock starts. I chose the 10, 30 and 10 minute split; change it if you prefer.
- Tasks tab, column J: the same text for all 10 tasks.
- Not updated: paper counts and tiers (93 papers, Easy, Medium, Hard), the Papers tab and the Worksheet tab, which still describe the older 10-task plan.

## 5. The three unlabelled papers and where to label them
Tab: "Sampling frame (57 open-data)", column G ("Task type (JP: fill in the yellow cells only)"), rows 56 to 58, with a dropdown (it also has "Not a fit for any task type"):
https://docs.google.com/spreadsheets/d/1MGfw3A5-yjIGBl-WnWq6xBuR9cdokM8o2IpnqNR9Y_s/edit#gid=20261205

| Row | Paper | Pages | Data evidence |
| --- | --- | --- | --- |
| 56 | Butters et al. 2026, Automated analysis of reviewer feedback to understand funding evaluation | 41 | Hugging Face snsf-data and osf.io/mavz8 |
| 57 | He et al. 2026, Toward better pragmatic tagging of peer review: enhancing benchmark datasets via human-in-the-loop multi-agent collaboration | 25 | Hugging Face dataset andy8/HMCF and a GitHub repo |
| 58 | Nazarovets et al. 2026, Can Generative AI Assist Post-publication Peer Review? A Pilot Study on LLM-assisted Triage | 21 | GitHub repo panbibliotekar/code4papers |

PDFs: /Users/ppatel/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers/open-data/ (also in the private readings repo under pdfs/off-shoot-papers/open-data/). Read the abstract on page 1. They are unlabelled because they were not in the older hackathon Papers tab and no task type fits clearly from the title.

## 6. "Swap in error detection for claim verification, one group per task type"
I did not redo the draw because I could not tell which you mean:

| Reading | Result with the open-data papers |
| --- | --- |
| A. Five task types, one group each (Replication 10, Reporting 10, Review generation 10, Risk of bias 9, Error detection 3 papers) | 5 groups of about 6 people, not 10 triads. Error detection has only 3 papers. |
| B. Keep 10 triads: the same five task types, two groups each, Error detection in place of Claim verification | Error detection (3 papers) cannot make two groups. |
| C. Ten task types, one group each | Only 8 types have any open-data paper (Score and decision prediction and Ethics have none); Plagiarism has 2, Novelty 3, Error 3. |

Question for JP: which reading (A, B or C)?
