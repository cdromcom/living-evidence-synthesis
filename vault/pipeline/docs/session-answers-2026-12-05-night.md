# Answers, 2026-12-05 (night): caching smoke test, API accounts, workflow document, hackathon sheet, unlabelled papers, groups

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
