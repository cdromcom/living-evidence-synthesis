---
type: template-spec
title: QUE tiers (primary, secondary, tertiary)
status: applied to the four pilot papers on 2026-11-30 (JP: show only primary questions in the MVP); 22 questions, 18 primary and 4 secondary, in `config/que_tiers.json`
written: 2026-11-29
updated: 2026-12-04
---

# QUE tiers: primary, secondary, tertiary (prototype, JP's idea of 2026-11-29)

Every question taken from a paper (QUE) carries one tier. The tier says how directly the question answers part of the **overarching research question** (the page in `sysrev/indexes/`; its table is in `pipeline/provenance/overarching-rq.json`, which still holds the PICOST letters P, I, C, O, S, T. JP decided on 2026-12-04 that the overarching question may be written in PIRD-OT and the extraction schema is PIRD-OT; a side-by-side draft is in `PROPOSAL - overarching RQ in PIRD-OT (for JP review).md`, and the JSON is not changed until JP approves it. The tests below keep the PICOST letters until then). It mirrors `Spec - EVD tiers.md`: the same three words, decided against the same fixed target.

| Tier | Test (all must be true) | Typical question | Links up |
|---|---|---|---|
| **primary** | An answer would fill in one cell of the overarching RQ: an AI system (I) evaluating scholarly work (P), measured as accuracy, speed or cost (O), in a benchmark (S). | "How accurately can LLMs predict whether conferences will accept research reports?" | `answers_RQ`: the PICOST elements it fills, for example `P, I, O` |
| **secondary** | About the evaluation setting, not the AI's performance itself, and an answer changes how a primary answer should be read: the human baseline, a factor that explains a result, or how people accept the output. | "How fair are human peer reviews of research reports?", "How does reviewer expertise affect the quality of LLM-generated peer reviews?" | `supports_QUE`: the primary question(s) it qualifies (required) |
| **tertiary** | Anything left over that a paper asks but the overarching RQ does not need: a question about the data or tool itself, or outside the scope (other documents, other uses of AI). Kept so nothing is lost; reviewed at the end. | "How many reports does the corpus hold per year?" | none required |

**Rules.**
1. The tier is decided against the overarching RQ, not against the paper's own goal.
2. A secondary question must name the primary question(s) it supports (`supports_QUE`). One with no primary parent is a sign that the primary question is missing from the vault or that the tier is wrong.
3. A primary question must name which PICOST elements of the overarching RQ it fills (`answers_RQ`). If it fills none, it is not primary.
4. Evidence follows the same chain: an EVD answers a question; a secondary EVD (see `Spec - EVD tiers.md`) answers the questions that all of its parent EVDs answer. The tier of a QUE does not change the tier of its evidence.
5. **MVP scope (JP, 2026-11-30): only primary questions are shown**, with the evidence, claims and caveats that connect to them (`scripts/que_scope.py`). The tiers are stored in `config/que_tiers.json`; `lives_run.py` calls `que_tier.py propose` after drafting (Sonnet 5.5) and stops at the review stop `question_tiers` until a person has confirmed them (`que_tier.py review RUN`). Secondary and tertiary questions stay in the run files and can be shown again with `--all-nodes`.
6. A human confirms every tier; the model's proposal and reason are stored (`que_tier_reason`) and shown at the stop `node_review`.

**Properties on the QUE page (also in `T - Question`).**
`que_tier: primary | secondary | tertiary`, `que_tier_reason: <one sentence>`, `answers_RQ: <PICOST letters>` (primary), `supports_QUE: <links>` (secondary).

## Prompt test (JP asked on 2026-11-30 whether a justification improves accuracy)
Both prompts ask for a reason. In `que-tier-v1` the answer lists the tier first and the reason after it; in `que-tier-v2` the reason (what the question measures, which cell of the overarching question it fills, whether it explains a primary answer) is written first and the tier follows from it. Test: 22 questions of the four pilot papers, tiers confirmed by JP as the reference, Sonnet 5.5 (medium) in batch mode, two repeats of each prompt (4 batches, about $0.02 in all). v1: 19 of 22 tiers the same as JP's in both repeats (86%); v2: 21 of 22 in both repeats (95%). The primary versus not-primary decision, which decides what is shown, had the same counts. The differences are Tyser Q-Q2 and Q-Q3 (v1 called both tertiary; v2 called them primary, as JP did) and Woelfle Q-Q2 (both prompts: secondary, JP: primary). Only 22 questions from 4 papers, the same questions in both arms, and JP set the Tyser tiers after reading an earlier proposal, so this is a small test, not a measurement of accuracy. `que_tier.py` uses v2. The test ran at medium effort; since 30 Nov (JP: accuracy is paramount) the role `question_tier` runs at high effort, and the output limit was raised from 4,000 to 16,000 tokens for the extra thinking. The high-effort result has not been measured.

## Proposal for the 19 questions (history; superseded 2026-11-30)
The tiers in force are in `config/que_tiers.json`, confirmed by JP on 2026-11-30: 22 questions of the four pilot papers, 18 primary and 4 secondary (counted from the file on 2026-12-04). Tyser Q-Q2 and Q-Q3 are primary (Log 2026-11-30). The vault has 15 QUE pages. The table below is the earlier proposal, kept as history.

| Question | Tier | Reason |
|---|---|---|
| Woelfle Q-Q1 LLM appraisals match human consensus | primary | accuracy of LLMs on appraisal, against humans (P, I, O) |
| Woelfle Q-Q3 reporting-guideline alignment | primary | accuracy on one appraisal task |
| Woelfle Q-Q4 methodological rigor | primary | accuracy on one appraisal task |
| Woelfle Q-Q5 clinical-trial design vs routine care | primary | accuracy on one appraisal task |
| Woelfle Q-Q7 combining multiple LLMs | primary | accuracy of an AI system built from several models |
| Woelfle Q-Q8 human plus LLM efficiency | primary | speed and effort (O) |
| Woelfle Q-Q2 which tasks reduce the work of consensus | primary | speed and effort (O) |
| Woelfle Q-Q6 accuracy as tasks get harder | secondary | explains the accuracy answers (supports Q-Q1, Q-Q3 to Q-Q5) |
| Sarol (merged) NLP models find inaccurate citations | primary | accuracy on a citation-checking task (a scholarly-evaluation task) |
| Bougie Q-Q3 and Tyser Q-Q1 LLM reviews vs human reviews in quality | primary | accuracy and quality of AI review |
| Bougie Q-Q4 predicting conference acceptance | primary | accuracy |
| Tyser Q-Q4 identifying errors in reports | primary | accuracy |
| Tyser Q-Q5 review scores match human scores | primary | accuracy |
| Tyser Q-Q6 how well LLMs review research reports | primary | broad accuracy question |
| Bougie Q-Q2 reviewer expertise and review quality | secondary | a factor that explains the review-quality answer (supports Q-Q3) |
| Bougie Q-Q6 fairness of human peer reviews | secondary | the human baseline the AI is compared with (supports Q-Q3) |
| Tyser Q-Q2 LLM agreement with human evaluators when ranking reviews | secondary | evaluates the evaluator that judges review quality (supports Tyser Q-Q1) |
| Tyser Q-Q3 predicting which review people prefer | secondary | same: evaluates the judge (supports Tyser Q-Q1) |
| Tyser Q-Q7 users' ratings of LLM reviews | secondary | acceptance by users, qualifies the quality answer (supports Tyser Q-Q1) |

History result of the proposal: 13 primary, 6 secondary, 0 tertiary. No question is tertiary yet; the tier is kept as the place for left-overs and out-of-scope questions, and for the 23 older questions in the vault once they are rebuilt.

## Open points for JP
- **Is "judge" quality secondary?** Closed 2026-11-30: JP made Tyser Q-Q2 and Q-Q3 primary.
- **Cost and speed:** no current question asks about cost or speed on its own (Woelfle's cost and run-time evidence has no question). A primary "cost and speed" question per paper type may be missing from the vault.
- **Merged questions:** an earlier rule said the tier of a merged question is the highest tier of its members. No "highest" logic was found in `que_tier.py`, `que_scope.py` or `question_merges.py` (other files not searched), so the rule is not implemented. Implement it or delete it; JP decides.
