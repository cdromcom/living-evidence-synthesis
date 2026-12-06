---
dg_type: Source
status: test, not validated
citekey: woelfleBenchmarkingHumanAICollaboration2024
title: "Benchmarking Human–AI collaboration for common evidence appraisal tools"
authors: "Tim Woelfle, Julian Hirt, Perrine Janiaud, Ludwig Kappos, John P.A. Ioannidis, Lars G. Hemkens"
year: "2024"
venue: "Journal of Clinical Epidemiology 175 (2024) 111533"
doi: 10.1016/j.jclinepi.2024.111533
written_by: GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)
prompt: src-write-v3
judged_by: Gemini 4 Neon (gemini-4-neon, medium effort, batch)
run_id: 2026-11-27_batch02
checked_by: write_src.py checks only; no human has read this page
---
	
> [!warning] Test page, not validated. 9 item(s) are flagged for a human to examine in `woelfleBenchmarkingHumanAICollaboration2024.audit.json`. No person has read this page.

> [!info]- Properties
>
> | Property | Value | Source |
> | --- | --- | --- |
> | `dg_type` | Source | template |
> | `status` | test, not validated | write_src.py |
> | `keywords` | not available | not extracted by the pipeline yet |
> | `rating` | not rated | set by JP after review |
> | `tags` | dg/source, appraisal/construct-validity/some-concerns, appraisal/internal-validity/some-concerns, appraisal/external-validity/some-concerns, appraisal/statistical-rigor/some-concerns, trust/reproducibility/low-risk, rigor/baseline-adequacy/addressed, rigor/human-baseline/addressed, rigor/train-dev-test/not-addressed, rigor/ablation-experiments/partial, rigor/prompt-engineering/addressed, rigor/confidence-intervals/addressed, rigor/chance-corrected-metrics/addressed, rigor/multiple-comparisons/not-addressed, rigor/data-leakage/unresolved, rigor/statistical-power/not-addressed, rigor/sample-size-estimation/not-done, rigor/study-type/exploratory, transparency/effect-size/addressed, transparency/exact-p-values/not-addressed, integrity/spin/addressed, top/study-registration/not-disclosed, top/study-protocol/not-disclosed, integrity/ethical-approval/not-applicable, integrity/funding-disclosure/disclosed, integrity/coi-disclosure/disclosed, top/code-check/addressed, top/repository-check/addressed | quality-signals export (signal tag plus rating) |
> | `doi` | 10.1016/j.jclinepi.2024.111533 | extraction (picost) |
> | `license` | http://creativecommons.org/licenses/by/4.0/ | link check in the provenance store |
> | `license_source` | provenance link check |  |
> | `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
> | `citationCount` | 60 | OpenAlex, provenance store |
> | `citationCountSource` | OpenAlex |  |
> | `predatoryPublisherFlag` | not available | not checked |
> | `critiqueStatus` | not available | not checked |
> | `authors` | Tim Woelfle; Julian Hirt; Perrine Janiaud; Ludwig Kappos; John P.A. Ioannidis; Lars G. Hemkens | extraction (picost) |
> | `authorTrackRecord` | OpenAlex lists no retracted research works for the 6 authors with an OpenAlex id. 1 letter, editorial, erratum or retraction-notice record(s) were ignored. | OpenAlex, provenance store |
> | `pubType` | journal-article | provenance store |
> | `selfCitationRate` | 0.077 | provenance store |
> | `selfCitationChecked` | 3 of 39 references had author metadata sharing an author | provenance store |
> | `doajListed` | no | DOAJ, provenance store |
> | `pubpeerCommentCount` | 0 | PubPeer, provenance store |
> | `crossNodeChecked` | not available | needs the cross-node check |
> | `crossNodeCorroborated` | not available | needs the cross-node check |
> | `nameConsistency` | not available | not checked |
> | `nameConsistencyNote` | not available |  |
> | `apaTitle` | Benchmarking Human–AI collaboration for common evidence appraisal tools | extraction (picost) |
> | `apaContainer` | Journal of Clinical Epidemiology 175 (2024) 111533 | extraction (picost) |
> | `apaYear` | 2024 | extraction (picost) |
> | `apaVolume` | not available | needs the Crossref record |
> | `apaArticleNumber` | not available | needs the Crossref record |
> | `apaLandingUrl` | https://doi.org/10.1016/j.jclinepi.2024.111533 | built from the DOI |
> | `apaAuthors` | Tim Woelfle; Julian Hirt; Perrine Janiaud; Ludwig Kappos; John P.A. Ioannidis; Lars G. Hemkens | extraction (picost) |
> | `peerReviewStatus` | peer-reviewed | provenance store |
> | `peerReviewNote` | Published as journal-article in Journal of Clinical Epidemiology (2024), a venue of type journal in OpenAlex. | provenance store |
> | `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 | call log of the run |
> | `curatedWithModelDate` | 2026-11-28 | call log of the run |
> | `citekey` | woelfleBenchmarkingHumanAICollaboration2024 | vault |
> | `nodeTypeId` | assigned when the page is written to the vault |  |
> | `nodeInstanceId` | assigned when the page is written to the vault |  |

> [!success] **Summary**
> How closely do language models match expert judgments about systematic review reporting, review methods, and how well clinical trials reflect routine care? Could they spare a second reviewer some work? The authors compared individual models, groups of models, and human–model pairs against existing expert consensus ratings. Models alone agreed with consensus less often than individual humans did. Requiring models to agree improved accuracy on the items they kept, but sent more items back to humans. Pairing a model with a human looked promising for reporting and methods checks, but less useful for judging trial design. The study measured agreement with a limited expert reference, not how much time reviewers actually saved.


### ❓ Question

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]] How closely do appraisals by large language models (LLMs) match human consensus?

- [[sysrev/dgraph/questions/QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus|QUE Q-Q2 - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus]] Which appraisal tasks might require less work for a second reviewer when the first reviewer works with an LLM?

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]] How accurately can LLMs judge whether systematic reviews meet reporting guidelines?

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]] How accurately can LLMs judge the rigor of systematic review methods?

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]] How accurately can LLMs judge how closely clinical trial designs reflect routine care?

- [[sysrev/dgraph/questions/QUE - How does LLM accuracy change as evidence appraisal tasks get harder|QUE Q-Q6 - How does LLM accuracy change as evidence appraisal tasks get harder]] How does LLM accuracy change across appraisal tasks of increasing difficulty?

- [[sysrev/dgraph/questions/QUE - Does combining multiple LLMs improve accuracy in evidence appraisal|QUE Q-Q7 - Does combining multiple LLMs improve accuracy in evidence appraisal]] Does requiring multiple model ratings to agree improve appraisal accuracy?

- [[sysrev/dgraph/questions/QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters|QUE Q-Q8 - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters]] Could pairing a human with an LLM make appraisal more efficient than using two human raters?


### 🔬 Methods

- **Design.** The study benchmarked model ratings against existing consensus ratings from independent human raters who resolved disagreements by discussion.

- **Tools.**
  - **PRISMA:** Preferred Reporting Items for Systematic Reviews and Meta-Analyses, a checklist for review reporting.
  - **AMSTAR:** A Measurement Tool to Assess Systematic Reviews, a checklist for review methods.
  - **PRECIS-2:** Pragmatic Explanatory Continuum Indicator Summary 2, a tool for judging how closely trial design reflects routine care (Section 2.1, p. 2).
  - **Claude-3-Opus:** Anthropic model that assessed page images, including figures and tables (Section 2.2, pp. 2–3).
  - **Claude-2:** Older Anthropic model that assessed extracted text (Table 1, p. 3; Section 2.2, pp. 2–3).
  - **GPT-4:** OpenAI model that assessed extracted text in the version tested (Table 1, p. 3; Section 2.2, p. 3).
  - **GPT-3.5:** Older OpenAI model that assessed extracted text (Table 1, p. 3; Section 2.2, pp. 2–3).
  - **Mixtral-8x22B:** Open-source Mistral AI model that assessed extracted text (Table 1, p. 3; Section 2.2, pp. 2–3).

- **Sample.** The benchmark used 112 pediatric surgery systematic reviews and meta-analyses for PRISMA and AMSTAR, and 56 randomized trials from PragMeta for PRECIS-2 (Section 2.1, p. 2). Usable ratings varied by model; the second rater’s individual PRISMA and AMSTAR ratings were missing for 15 reviews (Table 2, p. 5).

- **Procedure.**
  1. Use independent human ratings and their consensus as the reference.
  2. Prompt each model to quote evidence from each research report and give an item rating.
  3. Repeat model runs at minimal randomness to measure how often each model gives the same rating again.
  4. Compare individual human and model ratings with consensus using accuracy, the share of ratings that match exactly.
  5. Use Cohen’s kappa to account for chance agreement, with weighted kappa for the pooled trial pragmatism ratings.
  6. Combine model ratings and defer items that do not meet the chosen agreement threshold.
  7. Pair each human rater with each model and defer disagreements to a second human rater.
  8. Report accuracy on retained ratings alongside the deferring fraction, the share sent for human review.

**Table 1, p. 3.** Model versions and query dates, selected columns. API means application programming interface.

| Company: LLM name (exact version identiﬁer) | Time of queries and API used |
| --- | --- |
| Anthropic: Claude-3-Opus (claude-3-opus-20240229) | April 2024 via Anthropic |
| Anthropic: Claude-2 (claude-2.0) | September 2023 via OpenRouter |
| OpenAI: GPT-4 (gpt-4-32k-0613) | September 2023 via OpenRouter |
| OpenAI: GPT-3.5 (gpt-3.5-turbo-16k-0613) | August 7, 2023 via OpenAI |
| Mistral AI: Mixtral-8x22B (Mixtral-8x22b-instruct-v0.1) | April 2024 via OpenRouter |


### 📊 Findings

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B checked 112 pediatric surgery systematic reviews against|EVD E-F1 - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B checked 112 pediatric surgery systematic reviews against PRISMA and agreed less with expert consensus than human rater 1 did (Cohen's kappa 0.40-0.51 vs. 0.81).]] **Models trailed humans on reporting checks.** Primary evidence. On PRISMA reporting, standalone models matched consensus on 63%–70% of ratings, versus 89% for the first human rater (Table 2, p. 5). PRISMA kappa against consensus was 0.40–0.51 for models versus 0.81 for that rater (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with|EVD E-F2 - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with AMSTAR and agreed less with expert consensus than human rater 1 did (Cohen's kappa 0.27-0.56 vs. 0.80).]] **Models trailed humans on review methods.** Primary evidence. On AMSTAR review methods, standalone models matched consensus on 53%–74% of ratings, versus 89% for the first human rater (Table 2, p. 5). AMSTAR kappa against consensus was 0.27–0.56 for models versus 0.80 for that rater (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and|EVD E-F3 - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and agreed less with consensus than human rater 1 did (weighted Cohen's kappa 0.01-0.12 vs. 0.57).]] **Models struggled most with trial pragmatism.** Primary evidence. On PRECIS-2 trial pragmatism, standalone models matched consensus on 38%–55% of ratings, versus 75% for the first human rater (Table 2, p. 5). PRECIS-2 weighted kappa against consensus was 0.01–0.12 for models versus 0.57 for that rater (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric|EVD E-F4 - Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric surgery systematic reviews and 56 PragMeta trials (mean accuracy 63% vs. 57-59%; mean Cohen's kappa 0.40 vs. 0.24-0.31).]] **Claude led on average, not everywhere.** Primary evidence. Across PRISMA reporting, AMSTAR methods, and PRECIS-2 pragmatism, Claude-3-Opus averaged 63% agreement with consensus versus 57%–59% for the other models (Section 3.1.2, p. 6). On PRECIS-2 trial pragmatism, GPT-3.5 matched consensus more often than Claude-3-Opus, 55% versus 45% (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRISMA for 112 pediatric|EVD E-F5 - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRISMA for 112 pediatric surgery systematic reviews when all 9 ratings matched vs. 5 (Cohen's kappa 0.77 vs. 0.59; deferred 74% vs. 4%).]] **Stricter model agreement improved reporting ratings.** Primary evidence. Requiring nine matching ratings instead of five raised retained PRISMA reporting agreement with consensus from 75% to 88% (Table 3, p. 7). The share of PRISMA items deferred rose from 4% to 74% (Table 3, p. 7).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on AMSTAR for 112 pediatric|EVD E-F6 - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on AMSTAR for 112 pediatric surgery systematic reviews when all 9 ratings matched vs. 5 (Cohen's kappa 0.82 vs. 0.56; deferred 84% vs. 6%).]] **Stricter agreement sent most methods items back.** Primary evidence. Requiring nine matching ratings instead of five raised retained AMSTAR methods agreement with consensus from 74% to 89% (Table 3, p. 7). The share of AMSTAR items deferred rose from 6% to 84% (Table 3, p. 7).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized|EVD E-F7 - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized trials from PragMeta when all 9 ratings matched vs. 5 (weighted Cohen's kappa 0.49 vs. 0.11; deferred 88% vs. 18%).]] **Unanimity left few pragmatism ratings to use.** Primary evidence. Requiring nine matching ratings instead of five raised retained PRECIS-2 trial pragmatism agreement with consensus from 64% to 79% (Table 3, p. 7). The table shows PRECIS-2 deferral rising from 18% to 88% (Table 3, p. 7). The results prose instead gives 29% as the lower figure (Section 3.1.3, p. 7).

- [[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone on items where they agreed (Cohen's kappa 0.92; accuracy 96%; deferred to a second rater 35%).]] **Human and model agreement filtered reporting items.** Primary evidence, not yet confirmed by a human. On PRISMA reporting, the first rater with Claude-2 matched consensus on 96% of retained items, versus 89% for the rater overall (Tables 2 and 3, pp. 5 and 7). The Claude-2 pair deferred 35% of PRISMA items, versus 25% with GPT-4, whose retained ratings matched consensus 89% of the time (Table 3, p. 7).

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater alone on items where they agreed (Cohen's kappa 0.92; accuracy 95%; deferred to a second rater 30%).]] **Two methods pairings illustrate the trade-off.** Primary evidence. With the first rater, Claude-3-Opus matched AMSTAR methods consensus on 95% of retained ratings and GPT-3.5 on 96% (Table 3, p. 7). Claude-3-Opus deferred 30% of AMSTAR items, compared with 52% for GPT-3.5 (Table 3, p. 7). The results prose gives 95% as the upper figure for retained AMSTAR agreement (Section 3.1.4, p. 8).

- [[sysrev/dgraph/evidence/EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2|EVD E-F10 - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2 ratings of 56 randomized trials from PragMeta (1 of 10 human–AI pairs).]] **Most trial pragmatism ratings still needed review.** Primary evidence. The first rater with GPT-3.5 matched PRECIS-2 consensus on 86% of retained ratings, versus 75% for the rater overall (Tables 2 and 3, pp. 5 and 7). This pair deferred 71% of trial pragmatism ratings, versus 76% with GPT-4 (Table 3, p. 7). The authors found that only the second rater with GPT-3.5 significantly exceeded its human rater’s overall PRECIS-2 accuracy (Section 3.1.4, p. 8).

- [[sysrev/dgraph/evidence/EVD - Two human raters appraising 112 pediatric surgery systematic reviews and 56 PragMeta trials matched consensus less|EVD E-F11 - Two human raters appraising 112 pediatric surgery systematic reviews and 56 PragMeta trials matched consensus less often on PRECIS-2 than on PRISMA or AMSTAR (accuracy 75% and 73% vs. 89% and 90% for PRISMA and 89% each for AMSTAR).]] **Both humans matched consensus least on pragmatism.** Secondary evidence. The first and second raters matched PRISMA reporting consensus on 89% and 90% of ratings, respectively, and both reached 89% on AMSTAR methods (Section 3.1.1, p. 5). On PRECIS-2 trial pragmatism, they matched consensus on 75% and 73%, respectively (Section 3.1.1, pp. 5–6).

- [[sysrev/dgraph/evidence/EVD - Human raters appraising 97 systematic reviews and 56 trials agreed less with each other on PRECIS-2 than on AMSTAR or|EVD E-F12 - Human raters appraising 97 systematic reviews and 56 trials agreed less with each other on PRECIS-2 than on AMSTAR or PRISMA (Cohen's kappa 0.29 weighted vs. 0.77 and 0.84).]] **Humans agreed least with each other on pragmatism.** Secondary evidence. Human raters agreed with each other on 91% of PRISMA reporting ratings, 88% of AMSTAR methods ratings, and 57% of PRECIS-2 trial pragmatism ratings (Table 2, p. 5). The corresponding kappas were 0.84, 0.77, and 0.29, with weighting for trial pragmatism (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - Across repeat PRISMA runs on 112 pediatric surgery systematic reviews, GPT 3.5, GPT-4, and Claude 2 agreed about as|EVD E-F13 - Across repeat PRISMA runs on 112 pediatric surgery systematic reviews, GPT 3.5, GPT-4, and Claude 2 agreed about as well as humans, but Claude 3 Opus and Mixtral-8x22B agreed less (Cohen's kappa 0.90, 0.80, 0.83, 0.68, 0.46 vs. 0.84).]] **Repeatability varied across models on reporting.** Secondary evidence. For PRISMA reporting, repeat-run kappa was 0.90 for GPT-3.5 and 0.46 for Mixtral-8x22B, versus 0.84 between humans (Table 2, p. 5). Claude-2 and GPT-4 were closer to human agreement than Claude-3-Opus was on PRISMA reporting (Section 3.2, p. 8).

- [[sysrev/dgraph/evidence/EVD - On repeat AMSTAR runs for 112 pediatric surgery reviews, Claude 2 agreed more than humans, GPT-4 and GPT 3.5 about as|EVD E-F14 - On repeat AMSTAR runs for 112 pediatric surgery reviews, Claude 2 agreed more than humans, GPT-4 and GPT 3.5 about as much, and Claude 3 Opus and Mixtral-8x22B less (Cohen's kappa 0.91, 0.79, 0.79, 0.68, 0.44 vs. 0.77).]] **Claude repeated methods ratings most consistently.** Secondary evidence. For AMSTAR methods, repeat-run kappa was 0.91 for Claude-2 and 0.44 for Mixtral-8x22B, versus 0.77 between humans (Table 2, p. 5). GPT-4 and GPT-3.5 were closer to human agreement than Claude-3-Opus was on AMSTAR methods (Section 3.2, p. 8).

- [[sysrev/dgraph/evidence/EVD - On repeat PRECIS-2 runs for 56 PragMeta trials, GPT 3.5, Claude 2, Claude 3 Opus, and GPT-4 agreed more than humans|EVD E-F15 - On repeat PRECIS-2 runs for 56 PragMeta trials, GPT 3.5, Claude 2, Claude 3 Opus, and GPT-4 agreed more than humans, and Mixtral-8x22B agreed about as much (weighted Cohen's kappa 0.62, 0.71, 0.65, 0.68, 0.40 vs. 0.29).]] **Repeatable pragmatism ratings could still miss consensus.** Secondary evidence. On PRECIS-2 trial pragmatism, GPT-3.5 had a repeat-run weighted kappa of 0.62, versus 0.29 between humans (Table 2, p. 5). Yet its weighted kappa against PRECIS-2 consensus was 0.04, versus 0.57 for the first human rater (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - GPT-4 cost more than Mixtral-8x22B and took longer than GPT 3.5 to appraise 112 pediatric surgery systematic reviews|EVD E-F16 - GPT-4 cost more than Mixtral-8x22B and took longer than GPT 3.5 to appraise 112 pediatric surgery systematic reviews and 56 PragMeta trials (median API cost $1.15 vs. $0.012 per report; response time 2 minutes vs. about 10 seconds).]] **Model costs and response times differed.** Secondary evidence. Median API cost per report was $1.15 for GPT-4 versus $0.012 for Mixtral-8x22B (Table 1, p. 3). GPT-4 took about 2 minutes per report, versus about 10 seconds for GPT-3.5 (Table 1, p. 3).

- [[sysrev/dgraph/evidence/EVD - Claude 2 processed all 112 pediatric surgery reviews and 56 PragMeta trials, but Claude 3 Opus, GPT-4, GPT 3.5, and|EVD E-F17 - Claude 2 processed all 112 pediatric surgery reviews and 56 PragMeta trials, but Claude 3 Opus, GPT-4, GPT 3.5, and Mixtral-8x22B had persistent failures (1-3.6% on affected tasks; up to 13% needed repeat prompts for some models).]] **Some models could not rate every report.** Secondary evidence. Claude-2 processed all reports, whereas GPT-4 could not process 3 lengthy reports for the combined PRISMA and AMSTAR tasks (Section 3.3, p. 8). Claude-3-Opus, GPT-3.5, and Mixtral-8x22B needed repeat prompts for up to 13% of publications (Section 3.3, p. 8).

- [[sysrev/dgraph/evidence/EVD - LLMs appraising 112 systematic reviews and 56 RCTs quoted text close to the original (99% median similarity; median|EVD E-F18 - LLMs appraising 112 systematic reviews and 56 RCTs quoted text close to the original (99% median similarity; median quotes per report 14 for PRISMA, 7 for AMSTAR, and 10 for PRECIS-2).]] **Quotes closely matched source wording overall.** Secondary evidence. Median quote similarity to the original full text was 99% (Section 3.3, p. 8). Models supplied a median of 14 quotes per PRISMA report, 7 per AMSTAR report, and 10 per PRECIS-2 report (Section 3.3, p. 8). Some models quoted the instructions instead of the research report.

- [[sysrev/dgraph/evidence/EVD - Across appraisal approaches on 112 pediatric surgery systematic reviews and 56 PragMeta trials, median agreement with|EVD E-F19 - Across appraisal approaches on 112 pediatric surgery systematic reviews and 56 PragMeta trials, median agreement with human consensus and the share of judgments deferred, calculated by report or item, were similar to pooled results.]] **Results looked similar by report or item.** Secondary evidence. Median agreement with consensus by report or item was similar to pooled agreement. The same held for the share of ratings deferred.


### 💡 Claim supported

- [[sysrev/dgraph/claims/CLM - Individual LLMs performed worse than humans on all three tools, doing best on reporting, less well on methodological|CLM C-C1 - Individual LLMs performed worse than humans on all three tools, doing best on reporting, less well on methodological rigor, and too poorly on trial pragmatism to be useful in research practice.]] The tested models appraised evidence less accurately than humans on all three tools. They generally did best on reporting and worst on trial pragmatism.

- [[sysrev/dgraph/claims/CLM - Newer and larger LLMs did not always appraise evidence more accurately than older or smaller models|CLM C-C2 - Newer and larger LLMs did not always appraise evidence more accurately than older or smaller models.]] Newer or larger models did not always match expert consensus more closely than older or smaller models.

- [[sysrev/dgraph/claims/CLM - Combined LLM judgments matched human accuracy only when strict agreement thresholds left most items unrated|CLM C-C3 - Combined LLM judgments matched human accuracy only when strict agreement thresholds left most items unrated.]] At the strictest agreement thresholds, the retained model ratings approached individual human performance. That comparison does not establish equivalence across all items, because most items went back to humans.

- [[sysrev/dgraph/claims/CLM - Pairing the first human rater with an LLM may reduce the second rater's workload while keeping accuracy high for PRISMA|CLM C-C4 - Pairing the first human rater with an LLM may reduce the second rater's workload while keeping accuracy high for PRISMA and AMSTAR, but not for PRECIS-2.]] Pairing a human with a model could spare a second rater many reporting and methods judgments, but most trial pragmatism judgments still needed review. The study did not establish time savings.

- [[sysrev/dgraph/claims/CLM - Multimodal Claude 3 Opus averaged 63% accuracy versus 59% for text-only Claude 2, a modest gap the authors attributed|CLM C-C5 - Multimodal Claude 3 Opus averaged 63% accuracy versus 59% for text-only Claude 2, a modest gap the authors attributed more to model differences than to input format.]] The model that read page images had a modest average advantage over its text-only predecessor. The authors attributed more of the gap to model differences, but the comparison did not isolate input format.


### 🚧 Caveats

- [[sysrev/dgraph/caveats/CVT - Different prompts make it hard to compare the models directly|CVT V-V1 - Different prompts make it hard to compare the models directly.]] **Prompts differed by model.** The rankings do not isolate model capability from prompt design. The authors write that “averaging” provides only a broad view: "averaging their performance nevertheless gives a broad overview" (p. 6).

- [[sysrev/dgraph/caveats/CVT - Workload savings may be small if the second rater still needs to read items not assigned to them to understand the|CVT V-V2 - Workload savings may be small if the second rater still needs to read items not assigned to them to understand the items they must assess.]] **Fewer ratings may not mean less reading.** A second rater may still need the full report to judge the deferred items. "if the context of the nondeferred items needs to be read and understood anyway" (p. 9).

- [[sysrev/dgraph/caveats/CVT - Because the consensus ratings were public, the authors could not rule out their presence in training data without|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]] **Public ratings could have entered training data.** The study cannot rule out prior exposure to the benchmark answers. "only prospective replication of these results with new human consensus datasets would eliminate the risk" (p. 9).

- [[sysrev/dgraph/caveats/CVT - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more|CVT V-V4 - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.]] **The trial sample favored pragmatic designs.** The ranking of smaller models may change in a more balanced sample. "contains mostly pragmatic trials and few explanatory ones" (p. 9).

- [[sysrev/dgraph/caveats/CVT - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2|CVT V-V5 - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2.]] **The reporting and methods tools have changed.** Results from the older checklists may not carry over to the updated versions. "meaning the current results might only partly apply to them" (p. 9).

- [[sysrev/dgraph/caveats/CVT - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]] **Most models could not see images.** Text-only inputs could omit evidence from diagrams or tables. "include ﬂowcharts and sometimes tables are also presented as images" (p. 9).

- [[sysrev/dgraph/caveats/CVT - The reference standard was consensus between only two experts per dataset, not a definitive ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]] **Consensus was not ground truth.** An individual human rating helped form the reference against which it was judged. "the presented datasets contain ratings from only two human experts" (p. 9).

- [[sysrev/dgraph/caveats/CVT - Without measurements of the time humans spent appraising items and reaching consensus, the study could not quantify|CVT V-V8 - Without measurements of the time humans spent appraising items and reaching consensus, the study could not quantify time savings.]] **The study did not time human work.** The share of ratings deferred cannot tell readers how much time the workflow would save. "This means the efﬁciency and potential time savings cannot be quantiﬁed." (p. 10).

- [[sysrev/dgraph/caveats/CVT - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models|CVT V-V9 - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models.]] **The results apply to the tested setup.** Other prompts or models tuned for a specific tool could yield different results. "their performance is worse in more complex situations." (p. 9).


### 📭 Not reported

- Human time spent rating each report and item and reaching consensus.

- Exact kappa values and confidence intervals for the second human rater alone.

- Exact accuracy, kappa, and deferral rates for each pairing with the second human rater.

- Exact median agreement and deferral rates by report and by item.

- Exact PRISMA and AMSTAR prompt templates and model-specific prompt differences.

- Formal p-values for pairwise comparisons.

- Dates of the original human ratings and publication years of the appraised reports.

- Total API spending across runs and retries.

---

## Quality appraisal

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"Finally, the presented datasets do not contain information on how long it took the human raters to assess each publication and item individually and how long the consensus process took ..."* `p. 10` [S-01] |
| **Internal validity**: could the comparison be biased? | 🟡 | Some concerns. *"While differences in the prompts used complicate comparisons between individual LLMs, averaging their performance nevertheless gives a broad overview: The best average accuracy was achieved ..."* `p. 6` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"Third, 2 of the 3 tools used have seen updates in recent years: PRISMA 2020 [33] and AMSTAR-2 [34], meaning the current results might only partly apply to them."* `p. 9` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🟡 | Some concerns. *"The performance of combined LLMs at high-consistency thresholds (9/9 for PRISMA and AMSTAR and 8/9 for PRECIS-2) was statistically indifferent from human performance, evidenced by ..."* `p. 7` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟢 | Low risk. *"Codes and data are openly available on GitHub [29]. All prompt templates are in the Supplement."* `p. 5` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🟡 | Unresolved. *"Nevertheless, only prospective replication of these results with new human consensus datasets would eliminate the risk of train/test contamination."* `p. 9` [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟢 | Addressed. *"We quantified the agreement between human consensus and (1) individual human raters; (2) individual LLMs; (3) combined LLMs approach; (4) humaneAI collaboration."* `p. 1` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🔴 | Not addressed. Neon rates this not-addressed with medium confidence (one rater). [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🔴 | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🟢 | Addressed. *"Human rater 1 was an experienced systematic-reviewer and metaresearcher. Human rater 2 was either 1 of 2 experienced postgraduate MSc students in epidemiology with special training in ..."* `p. 2` [S-10] |
| **Confidence Intervals**: are point estimates accompanied by an interval? | 🟢 | Addressed. *"Bootstrapping with 1000 resamples on the publicationlevel was performed to derive 95% CIs."* `p. 3` [S-11] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🟢 | Addressed. *"Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa."* `p. 3` [S-12] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟢 | Addressed. *"Current LLMs alone appraised evidence substantially worse than humans. Pairing a first human rater with an LLM as humaneAI collaboration may reduce workload for the second human rater for ..."* `p. 10` [S-13] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟢 | Examined 148 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. [S-14] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟡 | Partial. *"By consecutively increasing the consistency threshold from 5/9 to finally 9/9, accuracies and deferring fractions increased gradually (Fig 3)."* `p. 7` [S-15] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/timwoelfle/Evidence-Appraisal-AI meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier ... [S-16] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. [S-17] |

## TRIPOD-LLM reporting

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| # | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ⚠️ | Partly reported. *"Benchmarking Human–AI collaboration for common evidence appraisal tools ... Benchmarking Human–AI collaboration for common evidence appraisal tools"* [S-18] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"While their potential to facilitate systematic reviews is generally acknowledged, there is an increasing discussion of their limitations and of the need for caution in using these tools ..."* `p. 2` [S-19] |
| **3b** | Background: target population | ✅ | Fully reported. *"Finally, we aimed to combine individual human raters with LLMs and to evaluate whether such humaneAI collaboration might outperform a traditional consensus process of multiple human raters ..."* `p. 2` [S-20] |
| **4** | Objectives | ✅ | Fully reported. *"Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) ..."* `p. 2` [S-21] |
| **5a** | Data sources | ✅ | Fully reported. *"For reporting and methodological rigor, we used human assessments of PRISMA and AMSTAR for 112 systematic reviews and meta-analyses in the field of pediatric surgery (data kindly shared by ..."* `p. 2` [S-22] |
| **5b** | Data points + distribution | ✅ | Fully reported. *"Figure 2. Confusion matrices for ‘‘agreement’’ (blue) and ‘‘disagreement’’ (red) with human consensus for the three tools (in rows)."* `p. 4` [S-23] |
| **5c** | Date range of data | ❌ | Not reported. Neon rates this not-reported with medium confidence (one rater). [S-24] |
| **5d** | Pre-processing / quality checks | ⚠️ | Partly reported. *"The 4 other models could only process full text (extracted by us) and no images. While later versions of GPT-4 were also multimodal, the version we used (gpt-4-32k-0613) had no vision ..."* `p. 3` [S-25] |
| **5e** | Missing / imbalanced data | ⚠️ | Partly reported. *"Claude-3-Opus could persistently not process 3 of 112 (2.7%) publications for PRISMA and AMSTAR because of the output being blocked by Anthropic’s content filtering policy or being too ..."* `p. 8` [S-26] |
| **6a** | LLM name + version | ✅ | Fully reported. *"Table 1. LLMs used: name, context length, timeframe of queries and API used, median cost and response time per publication."* `p. 3` [S-27] |
| **6b** | Development process | ✅ | Fully reported. *"We used 4 proprietary LLMs (Anthropic’s Claude-3- Opus and Claude-2 [18,19] and OpenAI’s GPT-4 and GPT-3.5 [20,21]) and 1 open-source LLM (Mistral AI’s Mixtral-8x22B [22]), Table 1."* `p. 2` [S-28] |
| **6c** | Inference settings / prompting | ✅ | Fully reported. *"We performed LLM prompts twice (ie, in duplicate for Claude-3-Opus, Claude-2, GPT-4 [only 25% of publications, due to high cost], GPT-3.5, Mixtral-8x22B) and compared the ratings of each of ..."* `p. 5` [S-29] |
| **6d** | Output | ✅ | Fully reported. *"API querying, extraction of ratings, fixing minor formatting issues, and quantification of quote accuracy were performed in Python 3.11.4 using the parasail and rapidfuzz libraries [27,28]."* `p. 5` [S-30] |
| **6e** | Classification thresholds | ✅ | Fully reported. *"Items where the LLM aligned with the human rater were compared to human consensus. Inconsistent items were considered uncertain and thus ‘‘deferred to a second human rater’’."* `p. 5` [S-31] |
| **7a** | Quality metrics | ✅ | Fully reported. *"Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa ..."* `p. 3` [S-32] |
| **7b** | Relevance to downstream use | ✅ | Fully reported. *"Approximately onethird of the items would still need to be assessed by a second human rater, but sparing them two-thirds of the items might mean substantial workload reduction. Most models ..."* `p. 9` [S-33] |
| **7c** | Outcome definition | ✅ | Fully reported. *"Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa."* `p. 3` [S-34] |
| **7d** | Subjective interpretation | ✅ | Fully reported. *"In case human raters 1 and 2 rated differently, they discussed the item and agreed on a consensus on equal terms."* `p. 2` [S-35] |
| **7e** | Comparison | ✅ | Fully reported. *"We quantified the agreement between human consensus and (1) individual human raters; (2) individual LLMs; (3) combined LLMs approach; (4) humaneAI collaboration."* `p. 1` [S-36] |
| **8a** | Annotation guidelines | ✅ | Fully reported. *"PRIS- MA contains 27 items and AMSTAR 11 items (Supplement), rated as no/yes/not applicable (NA) [1,2]."* `p. 2` [S-37] |
| **8b** | Annotators + IAA | ✅ | Fully reported. *"Human inter-rater reliability measured by agreement was 91%, 88%, and 57% and by kappa 0.84, 0.77, nd 0.29 for PRISMA, AMSTAR, and PRECIS-2, respectively."* `p. 8` [S-38] |
| **8c** | Annotator background | ✅ | Fully reported. *"Human rater 1 was an experienced systematic-reviewer and metaresearcher. Human rater 2 was either 1 of 2 experienced postgraduate MSc students in epidemiology with special training in ..."* `p. 2` [S-39] |
| **9a** | Prompt design | ✅ | Fully reported. *"Details on LLM queries, prompt engineering, and the extraction of ratings and quotes can be found the Supplementary Methods."* `p. 3` [S-40] |
| **9b** | Prompt-development data | ❌ | Not reported. Neon rates this not-reported with medium confidence (one rater). [S-41] |
| **10** | Summarization | ➖ | Not applicable. *"Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) ..."* `p. 2` [S-42] |
| **11** | Instruction tuning / alignment | ➖ | Not applicable. *"We used 4 proprietary LLMs (Anthropic’s Claude-3- Opus and Claude-2 [18,19] and OpenAI’s GPT-4 and GPT-3.5 [20,21]) and 1 open-source LLM (Mistral AI’s Mixtral-8x22B [22]), Table 1."* `p. 2` [S-43] |
| **12** | Compute | ✅ | Fully reported. *"Mixtral-8x22B was the most affordable model with a median of $1.20 per 100 papers and GPT-4 the most expensive one with a median of $115.00. Model response speeds were ranging from /10 ..."* `p. 8` [S-44] |
| **13** | Ethical approval | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-45] |
| **14a** | Funding | ✅ | Fully reported. *"Funding: The research activities of RC2NB (Research Center for Clinical Neuroimmunology and Neuroscience Basel) are supported by the University Hospital and the University of Basel and the ..."* `p. 1` [S-46] |
| **14b** | Conflicts of interest | ✅ | Fully reported. *"There are no competing interests for any author."* `p. 10` [S-47] |
| **14c** | Protocol | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-48] |
| **14d** | Registration | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-49] |
| **14e** | Data availability | ✅ | Fully reported. *"Codes and data are openly available on GitHub [29]."* `p. 5` [S-50] |
| **14f** | Code availability | ✅ | Fully reported. *"Codes and data are openly available on GitHub [29]. All prompt templates are in the Supplement."* `p. 5` [S-51] |
| **15** | Patient/public involvement | ❌ | Not reported. Neon reported low confidence (not-reported); the fallback rater Sol rates this not-reported. [S-52] |
| **16a** | Flow of data | ⚠️ | Partly reported. *"Claude-3-Opus could persistently not process 3 of 112 (2.7%) publications for PRISMA and AMSTAR because of the output being blocked by Anthropic’s content filtering policy or being too ..."* `p. 8` [S-53] |
| **16b** | Characteristics | ⚠️ | Partly reported. *"For reporting and methodological rigor, we used human assessments of PRISMA and AMSTAR for 112 systematic reviews and meta-analyses in the field of pediatric surgery (data kindly shared by ..."* `p. 2` [S-54] |
| **16c** | Distribution comparison | ➖ | Not applicable. *"We used 4 proprietary LLMs (Anthropic’s Claude-3- Opus and Claude-2 [18,19] and OpenAI’s GPT-4 and GPT-3.5 [20,21]) and 1 open-source LLM (Mistral AI’s Mixtral-8x22B [22]), Table 1."* `p. 2` [S-55] |
| **16d** | N per analysis | ✅ | Fully reported. *"(2) Claude-2 0.51 (0.47e0.55) 2116/3024 (70%, 68%e72%) 0.83 (0.80e0.85) 2695/3024 (89%, 87%e91%)"* `p. 5` [S-56] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ⚠️ | Partly reported. *"While later versions of GPT-4 were also multimodal, the version we used (gpt-4-32k-0613) had no vision capabilities yet."* `p. 3` [S-57] |


---

### 🖼️ Grounding: tables and figures cited

> Grounding table (Table 1, p. 3): LLMs used: name, context length, timeframe of queries and API used, median cost and response time per publication.
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table1-p3.png]]

> Grounding table (Table 2, p. 5): Comparison of agreement between human consensus and (1) individual human rater 1; and (2) individual LLMs (Claude-3-Opus, Claude-2, GPT-4, GPT-3.5, Mixtral-8x22B) and their reliability
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

> Grounding table (Table 3, p. 7): Comparison of agreement between human consensus and (3) combined LLMs (consistent in 5 to 9 of 9 LLM ratings), (4) human-AI collaboration for each of the 3 tools.
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table3-p7.png]]


> [!info]- Evidence provenance (what each key in the two tables above points to)
>
> | Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.06 · Liquid d1.2-ultra 0.51 | Discussion, 4.1. Limitations; PDF p. 10 | "Finally, the presented datasets do not contain information on how long it took the human raters to assess each publication and item individually and how long the consensus process took (‘‘time on task’’). This means the efficiency and potential time savings cannot be quantified." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/construct-validity__neon.jpg|image]] |
> | S-02 | Internal Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.92 · Liquid d1.2-ultra 0.87 | Results, 3.1.2. Individual LLMs; PDF p. 6 | "While differences in the prompts used complicate comparisons between individual LLMs, averaging their performance nevertheless gives a broad overview: The best average accuracy was achieved by Claude-3-Opus (63%), followed by Claude-2 (59%), GPT-4 (59%), Mixtral- 8x22B (57%), and GPT-3.5 (57%)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/internal-validity__neon.jpg|image]] |
> | S-03 | External Validity | Some concerns | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.73 · Liquid d1.2-ultra 0.80 | Discussion, 4.1. Limitations; PDF p. 9 | "Third, 2 of the 3 tools used have seen updates in recent years: PRISMA 2020 [33] and AMSTAR-2 [34], meaning the current results might only partly apply to them." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/external-validity__neon.jpg|image]] |
> | S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.20 · Liquid d1.2-ultra 0.43 | Results, 3.1.3. Combined LLMs: consistency approach; PDF p. 7 | "The performance of combined LLMs at high-consistency thresholds (9/9 for PRISMA and AMSTAR and 8/9 for PRECIS-2) was statistically indifferent from human performance, evidenced by overlapping CIs for both accuracy and kappa, Table 3." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/statistical-rigor__neon.jpg|image]] |
> | S-05 | Reproducibility | Low risk | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.94 | Methods, 2.3.3. Code and data availability; PDF p. 5 | "Codes and data are openly available on GitHub [29]. All prompt templates are in the Supplement." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/reproducibility__neon.jpg|image]] |
> | S-06 | Data Leakage | Unresolved | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.99 · Liquid d1.2-ultra 0.97 | Discussion, 4.1. Limitations; PDF p. 9 | "Nevertheless, only prospective replication of these results with new human consensus datasets would eliminate the risk of train/test contamination." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/data-leakage__neon.jpg|image]] |
> | S-07 | Baseline Adequacy | Addressed | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.69 · Liquid d1.2-ultra 0.84 | Abstract, Study Design and Setting; PDF p. 1 | "We quantified the agreement between human consensus and (1) individual human raters; (2) individual LLMs; (3) combined LLMs approach; (4) humaneAI collaboration." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/baseline-adequacy__neon.jpg|image]] |
> | S-08 | Train/Dev/Test Hygiene | Not addressed | Gemini 4 Neon (medium) | n/a | Methods | Neon rates this not-addressed with medium confidence (one rater). | none |
> | S-09 | Multiple-Comparisons Correction | Not addressed | Gemini 4 Neon (high) | n/a | Methods, 2.3. Analyses and outcomes | Neon rates this not-addressed with high confidence (one rater). | none |
> | S-10 | Human-Baseline Comparability | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.72 · Liquid d1.2-ultra 0.79 | Methods, 2.1. Selecting datasets and evidence appraisal tools; PDF p. 2 | "Human rater 1 was an experienced systematic-reviewer and metaresearcher. Human rater 2 was either 1 of 2 experienced postgraduate MSc students in epidemiology with special training in PRECIS-2 assessment or a senior clinical epidemiologist and expert in pragmatic trial design." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/human-baseline__neon.jpg|image]] |
> | S-11 | Confidence Intervals | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.99 · Liquid d1.2-ultra 0.95 | Methods, 2.3.1. Agreement with human consensus; PDF p. 3 | "Bootstrapping with 1000 resamples on the publicationlevel was performed to derive 95% CIs." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/confidence-intervals__neon.jpg|image]] |
> | S-12 | Chance-Corrected Metrics | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.90 · Liquid d1.2-ultra 0.92 | Methods, 2.3.1. Agreement with human consensus; PDF p. 3 | "Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/chance-corrected-metrics__neon.jpg|image]] |
> | S-13 | Hype/spin | Addressed | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.62 · Liquid d1.2-ultra 0.60 | 5. Conclusion; PDF p. 10 | "Current LLMs alone appraised evidence substantially worse than humans. Pairing a first human rater with an LLM as humaneAI collaboration may reduce workload for the second human rater for the assessment of reporting (PRISMA) and methodological rigor (AMSTAR) while maintaining very high accuracy but not for more complex tasks such as assessing pragmatism of clinical trials (PRE- CIS-2)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/spin__neon.jpg|image]] |
> | S-14 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 148 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. Checks: Statistical accuracy (scripted) (ok, stat_checks.py and stat_checks_more.py, 2026-11-28) | none |
> | S-15 | Ablation Experiment(s) | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.77 · Liquid d1.2-ultra 0.80 | Results, 3.1.3. Combined LLMs: consistency approach; PDF p. 7 | "By consecutively increasing the consistency threshold from 5/9 to finally 9/9, accuracies and deferring fractions increased gradually (Fig 3)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/ablation-experiments__neon.jpg|image]] |
> | S-16 | Code Quality | script result | script, no model | n/a |  | https://github.com/timwoelfle/Evidence-Appraisal-AI meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier, readme_instructions. howfairis second opinion: 1 of 5. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-11-28); Code repository (flag, GitHub API, Software Heritage, Zenodo, 2026-11-28) | none |
> | S-17 | Data Quality | script result | script, no model | n/a |  | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-11-28); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-11-28) | none |
> | S-18 | 1: Title | Partial | Gemini 4 Neon (high) | n/a | Title | "Benchmarking Human–AI collaboration for common evidence appraisal tools ... Benchmarking Human–AI collaboration for common evidence appraisal tools" | none |
> | S-19 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.67 · Liquid d1.2-ultra 0.52 | Introduction; PDF p. 2 | "While their potential to facilitate systematic reviews is generally acknowledged, there is an increasing discussion of their limitations and of the need for caution in using these tools [10]. The efficacy of LLMs for screening and data extraction for systematic reviews has been highly mixed, but there appear to be scenarios where they can help with these tasks [11,12]." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-3a__neon.jpg|image]] |
> | S-20 | 3b: Background: target population | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.15 · Liquid d1.2-ultra 0.20 | Introduction; PDF p. 2 | "Finally, we aimed to combine individual human raters with LLMs and to evaluate whether such humaneAI collaboration might outperform a traditional consensus process of multiple human raters in efficiency." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-3b__neon.jpg|image]] |
> | S-21 | 4: Objectives | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 1.00 · Liquid d1.2-ultra 0.96 | Introduction; PDF p. 2 | "Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) and methodological rigor (AMSTAR) of systematic reviews, and degree of pragmatism of clinical trials (PRECIS-2)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-4__neon.jpg|image]] |
> | S-22 | 5a: Data sources | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.89 · Liquid d1.2-ultra 0.79 | Methods, Section 2.1; PDF p. 2 | "For reporting and methodological rigor, we used human assessments of PRISMA and AMSTAR for 112 systematic reviews and meta-analyses in the field of pediatric surgery (data kindly shared by Cullis and colleagues) [14]." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-5a__neon.jpg|image]] |
> | S-23 | 5b: Data points + distribution | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.04 · Liquid d1.2-ultra 0.19 | Results, Figure 2; PDF p. 4 | "Figure 2. Confusion matrices for ‘‘agreement’’ (blue) and ‘‘disagreement’’ (red) with human consensus for the three tools (in rows)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-5b__neon.jpg|image]] |
> | S-24 | 5c: Date range of data | Not reported | Gemini 4 Neon (medium) | n/a |  | Neon rates this not-reported with medium confidence (one rater). | none |
> | S-25 | 5d: Pre-processing / quality checks | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.61 · Liquid d1.2-ultra 0.49 | Methods, Section 2.2; PDF p. 3 | "The 4 other models could only process full text (extracted by us) and no images. While later versions of GPT-4 were also multimodal, the version we used (gpt-4-32k-0613) had no vision capabilities yet. Details on LLM queries, prompt engineering, and the extraction of ratings and quotes can be found the Supplementary Methods." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-5d__neon.jpg|image]] |
> | S-26 | 5e: Missing / imbalanced data | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.42 · Liquid d1.2-ultra 0.66 | Results, Section 3.3; PDF p. 8 | "Claude-3-Opus could persistently not process 3 of 112 (2.7%) publications for PRISMA and AMSTAR because of the output being blocked by Anthropic’s content filtering policy or being too long. Claude-2 was able to process all publications. GPT-4 could not process 3 lengthy publications (2.7%) for PRISMA and AMSTAR combined due to its context length." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-5e__neon.jpg|image]] |
> | S-27 | 6a: LLM name + version | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.18 · Liquid d1.2-ultra 0.49 | Methods, Table 1; PDF p. 3 | "Table 1. LLMs used: name, context length, timeframe of queries and API used, median cost and response time per publication." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-6a__neon.jpg|image]] |
> | S-28 | 6b: Development process | Fully | Gemini 4 Neon (high) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.43 · Liquid d1.2-ultra 0.57 | Methods, Section 2.2, Table 1; PDF p. 2 | "We used 4 proprietary LLMs (Anthropic’s Claude-3- Opus and Claude-2 [18,19] and OpenAI’s GPT-4 and GPT-3.5 [20,21]) and 1 open-source LLM (Mistral AI’s Mixtral-8x22B [22]), Table 1." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-6b__neon.jpg|image]] |
> | S-29 | 6c: Inference settings / prompting | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.80 · Liquid d1.2-ultra 0.80 | Methods, Section 2.3.2; PDF p. 5 | "We performed LLM prompts twice (ie, in duplicate for Claude-3-Opus, Claude-2, GPT-4 [only 25% of publications, due to high cost], GPT-3.5, Mixtral-8x22B) and compared the ratings of each of the 2 runs. Due to the nature of LLMs, these duplicate runs are not independent, which is why we consider their agreement ‘‘intrarater reliability’’. All application programming interface (API) queries were performed with minimal randomness (‘‘temperature’’ 0) to allow the highest possible intrarater reliability." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-6c__neon.jpg|image]] |
> | S-30 | 6d: Output | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.20 · Liquid d1.2-ultra 0.35 | Methods, Section 2.3.3; PDF p. 5 | "API querying, extraction of ratings, fixing minor formatting issues, and quantification of quote accuracy were performed in Python 3.11.4 using the parasail and rapidfuzz libraries [27,28]." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-6d__neon.jpg|image]] |
> | S-31 | 6e: Classification thresholds | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.25 · Liquid d1.2-ultra 0.44 | Methods, Section 2.3.1; PDF p. 5 | "Items where the LLM aligned with the human rater were compared to human consensus. Inconsistent items were considered uncertain and thus ‘‘deferred to a second human rater’’." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-6e__neon.jpg|image]] |
> | S-32 | 7a: Quality metrics | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.95 · Liquid d1.2-ultra 0.90 | Methods, Section 2.3.1; PDF p. 3 | "Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa. For the ordinal PRECIS-2 ratings, responses 1 and 2 (‘‘very’’ and ‘‘mostly explanatory’’) were pooled to ‘‘1/2’’ and responses 4 and 5 (‘‘very’’ and ‘‘mostly pragmatic’’) to ‘‘4/5’’ and a weighted version of Cohen’s kappa was used (Supplementary Table 1)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-7a__neon.jpg|image]] |
> | S-33 | 7b: Relevance to downstream use | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.23 · Liquid d1.2-ultra 0.48 | Discussion; PDF p. 9 | "Approximately onethird of the items would still need to be assessed by a second human rater, but sparing them two-thirds of the items might mean substantial workload reduction. Most models could thus be used to identify high-certainty ratings by the first human rater and filter out low-certainty ones to be deferred and double-checked. The second human rater would only have to rate these deferred items, leading to potential workload reduction." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-7b__neon.jpg|image]] |
> | S-34 | 7c: Outcome definition | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.94 · Liquid d1.2-ultra 0.88 | Methods, Section 2.3.1; PDF p. 3 | "Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-7c__neon.jpg|image]] |
> | S-35 | 7d: Subjective interpretation | Fully | Gemini 4 Neon (low); GPT-6.2 Sol (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.63 · Liquid d1.2-ultra 0.73 | Methods, Section 2.1; PDF p. 2; Methods, Selecting datasets and evidence appraisal tools; PDF p. 2 | "In case human raters 1 and 2 rated differently, they discussed the item and agreed on a consensus on equal terms." / "In case human raters 1 and 2 rated differently, they discussed the item and agreed on a consensus on equal terms." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-7d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-7d__sol.jpg|image]] |
> | S-36 | 7e: Comparison | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.77 · Liquid d1.2-ultra 0.73 | Abstract; PDF p. 1 | "We quantified the agreement between human consensus and (1) individual human raters; (2) individual LLMs; (3) combined LLMs approach; (4) humaneAI collaboration." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-7e__neon.jpg|image]] |
> | S-37 | 8a: Annotation guidelines | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.41 · Liquid d1.2-ultra 0.43 | Methods, Section 2.1; PDF p. 2 | "PRIS- MA contains 27 items and AMSTAR 11 items (Supplement), rated as no/yes/not applicable (NA) [1,2]." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-8a__neon.jpg|image]] |
> | S-38 | 8b: Annotators + IAA | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.11 · Liquid d1.2-ultra 0.26 | Results, Section 3.2; PDF p. 8 | "Human inter-rater reliability measured by agreement was 91%, 88%, and 57% and by kappa 0.84, 0.77, nd 0.29 for PRISMA, AMSTAR, and PRECIS-2, respectively." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-8b__neon.jpg|image]] |
> | S-39 | 8c: Annotator background | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.99 · Liquid d1.2-ultra 0.97 | Methods, Section 2.1; PDF p. 2 | "Human rater 1 was an experienced systematic-reviewer and metaresearcher. Human rater 2 was either 1 of 2 experienced postgraduate MSc students in epidemiology with special training in PRECIS-2 assessment or a senior clinical epidemiologist and expert in pragmatic trial design." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-8c__neon.jpg|image]] |
> | S-40 | 9a: Prompt design | Fully | Gemini 4 Neon (high) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.48 · Liquid d1.2-ultra 0.66 | Methods, Section 2.2; PDF p. 3 | "Details on LLM queries, prompt engineering, and the extraction of ratings and quotes can be found the Supplementary Methods." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-9a__neon.jpg|image]] |
> | S-41 | 9b: Prompt-development data | Not reported | Gemini 4 Neon (medium) | n/a |  | Neon rates this not-reported with medium confidence (one rater). | none |
> | S-42 | 10: Summarization | Not applicable | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.94 · Liquid d1.2-ultra 0.84 | Introduction; PDF p. 2 | "Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) and methodological rigor (AMSTAR) of systematic reviews, and degree of pragmatism of clinical trials (PRECIS-2)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-10__neon.jpg|image]] |
> | S-43 | 11: Instruction tuning / alignment | Not applicable | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.96 · Liquid d1.2-ultra 0.90 | Methods, Section 2.2, Table 1; PDF p. 2 | "We used 4 proprietary LLMs (Anthropic’s Claude-3- Opus and Claude-2 [18,19] and OpenAI’s GPT-4 and GPT-3.5 [20,21]) and 1 open-source LLM (Mistral AI’s Mixtral-8x22B [22]), Table 1." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-11__neon.jpg|image]] |
> | S-44 | 12: Compute | Fully | Gemini 4 Neon (high) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.50 · Liquid d1.2-ultra 0.74 | Results, Section 3.3, Table 1; PDF p. 8 | "Mixtral-8x22B was the most affordable model with a median of $1.20 per 100 papers and GPT-4 the most expensive one with a median of $115.00. Model response speeds were ranging from /10 seconds (GPT-3.5) to 2 minutes (GPT-4) per paper (Table 1)." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-12__neon.jpg|image]] |
> | S-45 | 13: Ethical approval | Not reported | Gemini 4 Neon (high) | n/a |  | Neon rates this not-reported with high confidence (one rater). | none |
> | S-46 | 14a: Funding | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.96 | Title page, Funding; PDF p. 1 | "Funding: The research activities of RC2NB (Research Center for Clinical Neuroimmunology and Neuroscience Basel) are supported by the University Hospital and the University of Basel and the Foundation Clinical Neuroimmunology and Neuroscience Basel, including grants from Novartis and Roche." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-14a__neon.jpg|image]] |
> | S-47 | 14b: Conflicts of interest | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.95 | Declaration of competing interest; PDF p. 10 | "There are no competing interests for any author." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-14b__neon.jpg|image]] |
> | S-48 | 14c: Protocol | Not reported | Gemini 4 Neon (high) | n/a |  | Neon rates this not-reported with high confidence (one rater). | none |
> | S-49 | 14d: Registration | Not reported | Gemini 4 Neon (high) | n/a |  | Neon rates this not-reported with high confidence (one rater). | none |
> | S-50 | 14e: Data availability | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.95 | Methods, Section 2.3.3; PDF p. 5 | "Codes and data are openly available on GitHub [29]." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-14e__neon.jpg|image]] |
> | S-51 | 14f: Code availability | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.99 · Liquid d1.2-ultra 0.97 | Methods, Section 2.3.3; PDF p. 5 | "Codes and data are openly available on GitHub [29]. All prompt templates are in the Supplement." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-14f__neon.jpg|image]] |
> | S-52 | 15: Patient/public involvement | Not reported | Gemini 4 Neon (low); GPT-6.2 Sol (high) | n/a |  | Neon reported low confidence (not-reported); the fallback rater Sol rates this not-reported. | none |
> | S-53 | 16a: Flow of data | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.66 · Liquid d1.2-ultra 0.71 | Results, Section 3.3; PDF p. 8 | "Claude-3-Opus could persistently not process 3 of 112 (2.7%) publications for PRISMA and AMSTAR because of the output being blocked by Anthropic’s content filtering policy or being too long. Claude-2 was able to process all publications. GPT-4 could not process 3 lengthy publications (2.7%) for PRISMA and AMSTAR combined due to its context length." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-16a__neon.jpg|image]] |
> | S-54 | 16b: Characteristics | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.68 · Liquid d1.2-ultra 0.56 | Methods, Section 2.1; PDF p. 2 | "For reporting and methodological rigor, we used human assessments of PRISMA and AMSTAR for 112 systematic reviews and meta-analyses in the field of pediatric surgery (data kindly shared by Cullis and colleagues) [14]. PRIS- MA contains 27 items and AMSTAR 11 items (Supplement), rated as no/yes/not applicable (NA) [1,2]." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-16b__neon.jpg|image]] |
> | S-55 | 16c: Distribution comparison | Not applicable | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.75 · Liquid d1.2-ultra 0.80 | Methods, Section 2.2, Table 1; PDF p. 2 | "We used 4 proprietary LLMs (Anthropic’s Claude-3- Opus and Claude-2 [18,19] and OpenAI’s GPT-4 and GPT-3.5 [20,21]) and 1 open-source LLM (Mistral AI’s Mixtral-8x22B [22]), Table 1." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-16c__neon.jpg|image]] |
> | S-56 | 16d: N per analysis | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.82 · Liquid d1.2-ultra 0.76 | Results, Table 2; PDF p. 5 | "(2) Claude-2 0.51 (0.47e0.55) 2116/3024 (70%, 68%e72%) 0.83 (0.80e0.85) 2695/3024 (89%, 87%e91%)" | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-16d__neon.jpg|image]] |
> | S-57 | 18: LLM updating | Partial | Gemini 4 Neon (low); GPT-6.2 Sol (medium) | Perplexity Decider 1.3 0.57 · Liquid d1.2-ultra 0.76 | Methods, LLMs; PDF p. 3 | "While later versions of GPT-4 were also multimodal, the version we used (gpt-4-32k-0613) had no vision capabilities yet." | [[pipeline/provenance/quality-signal-screenshots/woelfleBenchmarkingHumanAICollaboration2024/tripod-18__sol.jpg|image]] |


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | Gemini 4 Neon | judged the Findings bullets; rated the two tables | extracted findings from the PDF, checked node details, fixed low-scoring EVDs, judged Findings bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4, evd-fix-v1, picost-v7, rate-signals-v3, src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; decision models rescore; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
> | GPT-6.2 Sol | wrote the prose; rated the two tables | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page, rated quality signals and TRIPOD items | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4, quote-check-v1, rate-signals-v3, recheck-v2, src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Findings; quote found in PDF by script; verifier models score it |
> | Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 | adjudicate-v2, draft-nodes-v4 | high, medium | not yet human-checked | person spot-checks |
> | Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |
>
> Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.
