---
dg_type: Source
status: test, not validated
citekey: Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua
title: "AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews"
authors: "Keith Tyser, Ben Segev, Gaston Longhitano, Xin-Yu Zhang, Zachary Meeks, Jason Lee, Uday Garg, Nicholas Belsten, Avi Shporer, Madeleine Udell, Dov Te'eni, Iddo Drori"
year: "2024"
venue: "arXiv"
doi: 
written_by: GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)
prompt: src-write-v3
judged_by: Gemini 4 Neon (gemini-4-neon, medium effort, batch)
run_id: 2026-11-27_batch04
checked_by: write_src.py checks only; no human has read this page
---

> [!warning] Test page, not validated. 42 item(s) are flagged for a human to examine in `Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua.audit.json`. No person has read this page.

> [!info]- Properties
>
> | Property | Value | Source |
> | --- | --- | --- |
> | `dg_type` | Source | template |
> | `status` | test, not validated | write_src.py |
> | `keywords` | not available | not extracted by the pipeline yet |
> | `rating` | not rated | set by JP after review |
> | `tags` | not available | quality-signals export (signal tag plus rating) |
> | `doi` | not available | extraction (picost) |
> | `license` | not available | link check in the provenance store |
> | `license_source` | not available |  |
> | `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
> | `citationCount` | not available | OpenAlex, provenance store |
> | `citationCountSource` | not available |  |
> | `predatoryPublisherFlag` | not available | not checked |
> | `critiqueStatus` | not available | not checked |
> | `authors` | Keith Tyser; Ben Segev; Gaston Longhitano; Xin-Yu Zhang; Zachary Meeks; Jason Lee; Uday Garg; Nicholas Belsten; Avi Shporer; Madeleine Udell; Dov Te'eni; Iddo Drori | extraction (picost) |
> | `authorTrackRecord` | not available | OpenAlex, provenance store |
> | `pubType` | not available | provenance store |
> | `selfCitationRate` | not available | provenance store |
> | `selfCitationChecked` | not available | provenance store |
> | `doajListed` | not available | DOAJ, provenance store |
> | `pubpeerCommentCount` | not available | PubPeer, provenance store |
> | `crossNodeChecked` | not available | needs the cross-node check |
> | `crossNodeCorroborated` | not available | needs the cross-node check |
> | `nameConsistency` | not available | not checked |
> | `nameConsistencyNote` | not available |  |
> | `apaTitle` | AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews | extraction (picost) |
> | `apaContainer` | arXiv | extraction (picost) |
> | `apaYear` | 2024 | extraction (picost) |
> | `apaVolume` | not available | needs the Crossref record |
> | `apaArticleNumber` | not available | needs the Crossref record |
> | `apaLandingUrl` | not available | built from the DOI |
> | `apaAuthors` | Keith Tyser; Ben Segev; Gaston Longhitano; Xin-Yu Zhang; Zachary Meeks; Jason Lee; Uday Garg; Nicholas Belsten; Avi Shporer; Madeleine Udell; Dov Te'eni; Iddo Drori | extraction (picost) |
> | `peerReviewStatus` | not available | provenance store |
> | `peerReviewNote` | not available | provenance store |
> | `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 | call log of the run |
> | `curatedWithModelDate` | 2026-11-28 | call log of the run |
> | `citekey` | Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua | vault |
> | `nodeTypeId` | assigned when the page is written to the vault |  |
> | `nodeInstanceId` | assigned when the page is written to the vault |  |

> [!success] **Summary**
> This preprint asks whether large language models (LLMs) can write useful peer reviews, judge review quality, predict human preferences, and spot problems in research reports. The authors compared anonymous reviews, tested reports with deliberately added errors, varied the review instructions, and collected user ratings.
>
> The authors conclude that model reviews can provide useful feedback and that venue guidelines and past statistics can bring recommendation scores closer to human scores. The top-ranked model still lost to human reviews head-to-head. The model penalized overclaiming more consistently than technical errors and reported higher confidence than human reviewers. The paper does not report how accurately the fine-tuned models predict preferences for peer reviews or how many users submitted ratings.


### ❓ Question

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]] How does the quality of model-written peer reviews compare with that of human-written reviews?

- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]] How closely do model judges and human judges agree when they rank peer reviews?

- [[sysrev/dgraph/questions/QUE - How well can LLMs predict which of two LLM-generated reviews people will prefer|QUE Q-Q3 - How well can LLMs predict which of two LLM-generated reviews people will prefer]] How well can a model predict which of two model-written reviews people will prefer?

- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q4 - How well can LLMs identify errors in research reports]] Which errors and omissions in research reports can models identify?

- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]] How closely do model review scores match human review scores?

- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]] How well can models review research reports?

- [[sysrev/dgraph/questions/QUE - How do users rate LLM-generated peer reviews|QUE Q-Q7 - How do users rate LLM-generated peer reviews]] How do users rate model-written peer reviews?


### 🔬 Methods

- [[sysrev/dgraph/evidence/EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command|EVD E-F1 - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command R+, Claude 3 Opus, and Gemini Pro (Bard) (Bradley-Terry scores 0.558 vs. 0.501, 0.277, 0.000, and -0.522).]] **Design.** The authors randomly matched anonymous reviews of the same report and compared the preferences of expert and model judges.

- **Tools.**
  - **Reviewer Arena.** Presents pairs of anonymous reviews and ranks reviewers from the votes.
  - **OpenReviewer.** Generates reviews and revision advice from reports and venue materials.
  - **Papers with Reviews.** Displays model reviews of public reports and collects user feedback.
  - **GPT-4 Turbo.** Wrote reviews and judged pairs of reviews (Tables 1 and 2, p. unnumbered).
  - **Command R+.** Wrote comparison reviews.
  - **Claude 3 Opus.** Wrote comparison reviews (Table 1, p. unnumbered).
  - **Gemini Pro (Bard).** Wrote comparison reviews.
  - **Chatbot Arena.** Supplied conversation preference data for fine-tuning, rather than peer-review preference data.

- **Sample.** Five experts received 150 reports with two anonymous reviews per report (Section 3, p. unnumbered). The paper does not give the initial pool size or exclusions for this comparison.

- **Procedure.**
  1. Collect human reviews from OpenReview.
  2. Generate model reviews of the same reports.
  3. Randomly assign a pair of anonymous reviews to each report.
  4. Ask experts and the model judge separately which review they prefer.
  5. Fit a Bradley-Terry model, which estimates each reviewer's relative strength from pairwise wins.
  6. Add venue documents in stages and compare model recommendation scores with human scores.
  7. Insert errors or remove material from reports and compare reviews of the originals and edits.
  8. Collect user ratings of model reviews.

- **Page locators.** The cited report pages have no printed page numbers.

**Table 3, p. unnumbered.** Conference reports collected with open reviews.

| Source | Number of Papers |
| --- | --- |
| ICLR 2024 | 7404 |
| ICLR 2023 | 4955 |
| NeurIPS 2023 | 12345 |
| NeurIPS 2022 | 10411 |


### 📊 Findings

- [[sysrev/dgraph/evidence/EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command|EVD E-F1 - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command R+, Claude 3 Opus, and Gemini Pro (Bard) (Bradley-Terry scores 0.558 vs. 0.501, 0.277, 0.000, and -0.522).]] **Experts ranked GPT-4 Turbo first overall.** Primary evidence. Bradley-Terry scores from expert preferences were 0.558 for GPT-4 Turbo, 0.501 for humans, and 0.277 for Command R+ (Table 1, p. unnumbered). Claude 3 Opus was the reference at 0.000, and Gemini Pro scored -0.522 (Table 1, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win|EVD E-F2 - GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win rates 27% vs. 73%).]] **Experts preferred human reviews head-to-head.** Primary evidence, not yet confirmed by a human. In direct comparisons, experts chose human reviews 73% of the time and GPT-4 Turbo reviews 27% (Figure 4, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro|EVD E-F3 - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro (Bard), and Command R+ (Bradley-Terry scores 0.179, 0.119, 0.000, -0.819, and -1.267).]] **The model judge matched the top ranks.** Primary evidence. GPT-4 Turbo and humans ranked first and second with both judges, but Command R+ moved from third with experts to last with the model (Tables 1 and 2, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its|EVD E-F4 - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its own to Claude 3 Opus, Command R+, and Gemini Pro (Bard) (own win rates 40% vs. humans; 67%, 73%, and 80% vs. the models).]] **The model judge also preferred human reviews head-to-head.** Primary evidence, not yet confirmed by a human. In direct comparisons, GPT-4 Turbo chose human reviews 60% of the time and its own reviews 40% (Figure 5, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after|EVD E-F5 - GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after adding area chair guidelines, and closest with prior conference statistics (means 7.21, 7.58, 7.62, 4.61, and 5.56 vs. 5.88).]] **Venue documents moved scores toward human ratings.** Primary evidence, not yet confirmed by a human. The paper and review form yielded a model mean recommendation of 7.21, compared with 5.88 for humans (Figure 14, p. unnumbered). Adding area chair guidelines lowered the model mean to 4.61, and adding prior conference statistics brought it to 5.56 (Figure 14, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents gave slightly lower recommendations but higher|EVD E-F7 - GPT-4 reviewing conference research reports with all venue documents gave slightly lower recommendations but higher confidence scores than humans (mean recommendation 5.58 vs. 5.92; confidence 3.85 vs. 3.67).]] **Model recommendations were lower, but confidence higher.** Primary evidence. With all venue documents, the model's mean recommendation was 5.58 versus 5.92 for humans (Figure 31, p. unnumbered). Its mean confidence was 3.85 versus 3.67 for humans (Figure 31, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to|EVD E-F9 - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to experts but better to GPT-4 (mean ratings on a 0-5 scale 4.76 vs. 4.80 from experts; 4.65 vs. 4.27 from GPT-4).]] **Judges differed on which reviews explained scores better.** Primary evidence, not yet confirmed by a human. On the 0 to 5 scale, experts rated model reviews 4.76 and human reviews 4.80 for explaining scores (Table 5, p. unnumbered). The model judge rated model reviews 4.65 and human reviews 4.27 on the same task (Table 5, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding|EVD E-F10 - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding revisions with both judges (mean ratings on a 0-5 scale 4.79 vs. 4.66 from experts; 4.27 vs. 4.14 from GPT-4).]] **Both judges rated model revision guidance higher.** Primary evidence, not yet confirmed by a human. Experts rated model reviews 4.79 and human reviews 4.66 for guiding revisions (Table 5, p. unnumbered). The model judge rated model reviews 4.27 and human reviews 4.14 on the same task (Table 5, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific|EVD E-F11 - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific content with experts but lower with GPT-4 (means on a 0-5 scale 4.68 vs. 4.53 from experts; 4.95 vs. 4.97 from GPT-4).]] **Judges differed on which reviews were more specific.** Primary evidence, not yet confirmed by a human. Experts rated model reviews 4.68 and human reviews 4.53 for report-specific content (Table 5, p. unnumbered). The model judge rated model reviews 4.95 and human reviews 4.97 on the same task (Table 5, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports made more false rejections than false acceptances against mean human|EVD E-F12 - GPT-4 reviewing conference research reports made more false rejections than false acceptances against mean human ratings (4 vs. 1 with accept at 7 or higher and reject at 3 or lower; 22 vs. 8 with accept at 6 or higher and reject at 4 or lower).]] **Model scores disagreed more often toward rejection.** Primary evidence. Against mean human ratings, the model had 4 false rejections versus 1 false acceptance at thresholds of at most 3 and at least 7 (Appendix E, p. unnumbered). At thresholds of at most 4 and at least 6, it had 22 false rejections versus 8 false acceptances (Appendix E, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - The model reviewing edited research reports penalized overclaiming most and technical errors least relative to the|EVD E-F13 - The model reviewing edited research reports penalized overclaiming most and technical errors least relative to the originals, though some edits left scores unchanged or raised them (mean changes about -3.4 vs. -1.7 points).]] **Overclaiming drew larger penalties than technical errors.** Primary evidence, not yet confirmed by a human. Compared with original reports, edits adding overclaiming drew the largest mean score penalty, while technical edits drew the smallest. Some edits left scores unchanged or increased them.

- [[sysrev/dgraph/evidence/EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human|EVD E-F15 - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human reviews than between human reviews (means 3.67 vs. 3.05 points; standard deviations 1.58 vs. 1.56).]] **The model found more shared points with humans.** Primary evidence. The model matched an average of 3.67 points between model and human reviews, compared with 3.05 between human reviews (Appendix I, p. unnumbered). The same model wrote the automated reviews and judged which points matched.

- [[sysrev/dgraph/evidence/EVD - OpenReviewer reviews scored at the high end of the user feedback scale on Papers with Reviews, with no human review|EVD E-F17 - OpenReviewer reviews scored at the high end of the user feedback scale on Papers with Reviews, with no human review comparison (observed scores 5-7 on a 1-7 scale).]] **Submitted user ratings were all high.** Primary evidence, not yet confirmed by a human. Users gave model reviews scores of 5 to 7 on a scale of 1 to 7 (Figure 10, p. unnumbered). The survey included no comparison with human-written reviews.

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing research reports across P1-P5 scored correctness lower and confidence higher than humans, and scored|EVD E-F6 - GPT-4 reviewing research reports across P1-P5 scored correctness lower and confidence higher than humans, and scored both novelty measures higher except at P4 (correctness 2.74-3.07 vs. 3.18; confidence 3.80-3.86 vs. 3.67).]] **Prompt changes did not remove higher model confidence.** Secondary evidence, not yet confirmed by a human. Across the venue prompts, the model rated its confidence higher and report correctness lower than human reviewers did.

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than|EVD E-F8 - GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than humans (mean correctness 2.81 vs. 3.22; technical novelty 2.83 vs. 2.64; empirical novelty 2.86 vs. 2.67).]] **The fully prompted model rated novelty higher.** Secondary evidence, not yet confirmed by a human. Technical novelty and significance averaged 2.83 for the model versus 2.64 for humans, and empirical novelty averaged 2.86 versus 2.67 (Figure 30, p. unnumbered). Correctness went the other way, at 2.81 versus 3.22 (Figure 30, p. unnumbered).

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for|EVD E-F14 - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for deleting related work, removing citations or changing equations; 4 for removing baseline comparisons; 3 for overclaiming).]] **The model spotted a flipped inequality.** Secondary evidence. For one report, the model gave the original 7, the version with changed equations 5, and the version with overclaiming 3 (Appendix G, p. unnumbered). The review flagged the reversed inequality in the changed proof.

- [[sysrev/dgraph/evidence/EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model|EVD E-F16 - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model reviewer pairs had in common (weighted Jaccard similarity across all overlap-set pairs mean 0.214, range 0.17-0.26).]] **Review overlap sets had limited similarity.** Secondary evidence, not yet confirmed by a human. Weighted Jaccard similarity, which compares shared points with all points while weighting match strength, averaged 0.214 across pairs of overlap sets (Appendix I, p. unnumbered). These sets came from human-only and human–model comparisons.

- [[sysrev/dgraph/evidence/EVD - The open-review dataset contained more research reports per NeurIPS year than per ICLR year (NeurIPS 2023 12,345|EVD E-F18 - The open-review dataset contained more research reports per NeurIPS year than per ICLR year (NeurIPS 2023 12,345; NeurIPS 2022 10,411; ICLR 2024 7,404; ICLR 2023 4,955).]] **The NeurIPS collections were larger than ICLR's.** Tertiary evidence. Each listed NeurIPS year contributed more reports than either listed ICLR year. These are corpus counts, not the number of reports in the preference experiment.


### 💡 Claim supported

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons|CLM C-C1 - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons.]] The authors conclude that model reviews aligned well with human reviews in blind expert evaluations and automated comparisons. The results support using model reviews for early feedback, not treating them as replacements for expert review.

- [[sysrev/dgraph/claims/CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human|CLM C-C2 - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers.]] Past conference statistics and venue guidance brought the model's average recommendation closer to the human average. Similar averages did not mean the model agreed with humans on individual reports.

- [[sysrev/dgraph/claims/CLM - The LLM detected some problems, such as overclaiming, more reliably than failures to follow expected scientific norms|CLM C-C3 - The LLM detected some problems, such as overclaiming, more reliably than failures to follow expected scientific norms.]] The model responded more consistently to overclaiming than to technical mistakes or departures from expected research norms.

- [[sysrev/dgraph/claims/CLM - Users who gave feedback generally rated OpenReviewer reviews as very good to exceptional|CLM C-C4 - Users who gave feedback generally rated OpenReviewer reviews as very good to exceptional.]] Users who submitted feedback rated the automated reviews from very good to exceptional. The paper does not establish how representative those users were.

- [[sysrev/dgraph/claims/CLM - The authors report that GPT-4 simulated a multi-role editorial process in minutes rather than the months a human|CLM C-C5 - The authors report that GPT-4 simulated a multi-role editorial process in minutes rather than the months a human process takes.]] The authors report simulating an editorial process in minutes rather than the months a human process takes. They did not establish that the simulated decisions matched human decisions.


### 🚧 Caveats

- [[sysrev/dgraph/caveats/CVT - The venue documents used to bring LLM review scores closer to human scores need yearly updates|CVT V-V1 - The venue documents used to bring LLM review scores closer to human scores need yearly updates.]] **Venue guidance needs upkeep.** The documents used to align reviews with venue standards need yearly updates. "however, they require yearly updates." is part of the authors' longer observation: "These venue-dependent documents result in our review score distributions being similar to human distributions and yielding quality reviews using the full range of scores; however, they require yearly updates." (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - Predictions of which review people will prefer may not generalize because different people can prefer different|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]] **Preferences depend on the judge.** A prediction trained on one set of preferences may not transfer to another readership. "different people may prefer different reviews" appears in the authors' statement: "A problem with applying the prediction of human preferences to reviews is that different people may prefer different reviews." (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - LLM evaluators can favor the first option or a longer review regardless of quality|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]] **Order and length can sway judges.** A model judge can favor a review for how it is presented rather than what it says. "longer, more detailed responses are preferred irrespective of quality" (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical|CVT V-V4 - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors.]] **Error detection varied by report.** High stated confidence did not establish that the model had checked technical or ethical issues. "The ability of the LLM also varies for different papers." (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did|CVT V-V5 - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did.]] **Calibration did not fix confidence.** Even with all the venue documents, model confidence ratings remained higher than human confidence ratings. "however, they were skewed to higher values compared with the human distributions for confidence." (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - Some users wanted more detailed explanations in review sections such as correctness|CVT V-V6 - Some users wanted more detailed explanations in review sections such as correctness.]] **Some users wanted fuller explanations.** Positive overall ratings did not rule out requests for clearer reasoning about correctness. "A few responses suggest that certain sections, such as correctness, could benefit from more detailed explanations or elaboration." (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]] **Model-only review introduces further risks.** The authors warn about false information and favoritism when models review without human oversight. "the risk of LLMs favoring results from similar LLMs" (p. unnumbered)

- [[sysrev/dgraph/caveats/CVT - GPT-4 struggled to identify when authors had not followed expected scientific norms|CVT V-V8 - GPT-4 struggled to identify when authors had not followed expected scientific norms.]] **Missing research norms were harder to spot.** A review that flags exaggerated claims may still miss departures from expected practice. "detecting cases in which the authors needed to follow expected norms." (p. unnumbered)


### 📭 Not reported

- Digital object identifier.

- Agreement among the expert judges in Reviewer Arena.

- Exact sample sizes for the prompt tests, blind evaluations, score disagreement analysis, error tests, summary comparisons, and score distribution comparisons.

- Number of user feedback submissions.

- Statistical significance tests or confidence intervals for rankings, win rates, blind ratings, prompt tests, and summary overlap.

- Quantitative performance of the fine-tuned preference predictors, such as accuracy, log loss, or competition rank.

- Empirical evaluation of figure analysis, adaptive review questions, or the simulated editorial dialogue.

- Exact time and cost per automated review.

- Dates of experiments, human evaluations, and user feedback collection.

---

### 🖼️ Grounding: tables and figures cited

> Grounding figure (Figure 4, p. None): Win rates between five reviewers (three closed LLMs, an open LLM, and a human reviewer) based on hu- man preferences.
> ![[Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua-src-figure4-p4.png]]

> Grounding figure (Figure 5, p. None): Win rates between five reviewers (three closed LLMs, an open LLM, and a human reviewer) based on GPT 4 Turbo preferences.
> ![[Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua-src-figure5-p5.png]]

> Grounding figure (Figure 10, p. None): User feedback: Histogram of the scores for the overall quality of the reviews.
> ![[Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua-src-figure10-p11.png]]

> Grounding figure (Figure 14, p. None): Ablation of in-context LLM review scores: Average and standard deviation scores of the human reviewers and LLM review for paper correctness, technical novelty and significance, empirical novelty and significance ...
> ![[Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua-src-figure14-p13.png]]

> Grounding figure (Figure 30, p. None): Comparison of score distributions of human reviews and GPT-4 with all documents (P5) for correctness, technical and empirical novelty, and significance.
> ![[Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua-src-figure30-p36.png]]

> Grounding figure (Figure 31, p. None): Comparison of score distributions of human reviews and GPT-4 with all documents (P5) for overall recommendation and confidence.
> ![[Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua-src-figure31-p36.png]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | Gemini 4 Neon | judged the Findings bullets | extracted findings from the PDF, checked node details, fixed low-scoring EVDs, judged Findings bullets | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4, evd-fix-v1, picost-v7, src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; decision models rescore; verdicts are audit flags for a person |
> | GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4, quote-check-v1, recheck-v2, src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Findings |
> | Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 | adjudicate-v2, draft-nodes-v4 | high, medium | not yet human-checked | person spot-checks |
> | Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |
>
> Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.
