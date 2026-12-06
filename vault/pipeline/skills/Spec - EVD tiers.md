---
type: template-spec
title: EVD tiers (primary, secondary, tertiary)
status: applied since the pilot (EVD pages carry `evd_tier` and `evd_tier_reason`); the 4 open questions below are closed or restated
written: 2026-11-25
updated: 2026-12-04
---

# EVD tiers: primary, secondary, tertiary (JP, 2026-11-25)

Every EVD is tied to the question (QUE) taken from its own paper (`answers_QUE`) and carries one tier. The tier says how directly the finding answers that question. The overarching research question is context only (`prompts/picost-v7.md`, version 4 note). There are no caps on findings per tier (JP, 2026-11-25; `lives_run.py` line 45).

| Tier | What it is | Typical examples | Draft loop |
|---|---|---|---|
| **primary** | A finding that answers the RQ directly: what the LLM or tool achieved on the task the RQ asks about, against its comparator. | Model A vs human raters on task T (kappa, F1, accuracy); the headline test of the paper's main claim. | Sol draft, writing-rules check, node-detail check |
| **secondary** | Meta or contextual information about a primary finding that helps a reader interpret, qualify or trust it. Always names the primary EVD(s) it supports. | Agreement among the human raters; dataset or sample properties; sensitivity to prompt or setting; failure analysis; cost or time; a quantified limitation. | Sol draft, writing-rules check, node-detail check |
| **tertiary** | Other context that may matter, only when it clearly adds something. | Descriptive statistics of the corpus; exploratory subgroup results; side findings. | Sol draft, writing-rules check, node-detail check |

**Rules.**
1. The tier is decided against the paper's own questions (`answers_QUE`), not against the overarching question. `lives_run.py --question` defaults to `project_question` and is context only.
2. A secondary EVD must list the primary EVD(s) it supports (`supports`). A secondary EVD with no primary parent is a sign the primary finding was missed or the tier is wrong.
3. One finding per EVD in every tier. Do not fold a secondary finding into the primary EVD's statement.
4. A paper may have no primary EVD for a given RQ (it answers a different question): then its findings are secondary or tertiary for this RQ, and the paper may belong to another QUE.
5. There is no cap on findings. The extraction lists every finding the paper reports and does not drop findings silently (`prompts/picost-v7.md`: "There is no limit on how many findings you list"). No script uses an `omitted` list. Since 2026-12-04 each finding is written in the PIRD-OT slots (Population, Index test, Reference test, Diagnosis of interest, Timeframe, one value each) plus a list of metrics (outcome, measure, value, unit), which replace the PICOST slots.
6. The EVD statement style, the 247-character limit, locators and quotes are the same in every tier (`Skill-templates.md`).

## Frontmatter fields added to the EVD template

```yaml
evd_tier: primary            # primary | secondary | tertiary
evd_tier_reason: ""          # one line: why this tier for this RQ
answers_QUE: ""              # [[QUE - ...]] the tier is defined against
supports_EVD: []             # for secondary and tertiary: [[EVD - ...]] of the primary finding(s)
```

## Review in the sheet

The run review sheet (`Review-sheets-spec.md`, tab Findings) shows the tier and its reason and has JP columns "tier right?" and "correct tier", so JP's corrections become the ground truth for tier accuracy.

## Open questions from the pilot (status checked 2026-12-04)
- Caps (6, 4, 2): closed. There are no caps (JP, 2026-11-25).
- Full debate or one draft: closed. Sol drafts alone in every tier, with no critique, vote or tiebreak (`config/models.json` roles; Log 2026-11-27 and 2026-11-28).
- Should the web app show tiers (primary first, secondary as "context")? Restated: the MVP shows only the evidence that connects to primary questions (JP, 2026-11-30; `Spec - QUE tiers.md`). Whether secondary evidence is shown as context is not decided.
- Do tertiary EVDs earn their cost? Still open.

> **Link model (JP, 2026-12-05).** QUEs are the central nodes (the dgnode). A CLM supports or refutes a QUE. An EVD supports or refutes a CLM. That is all: nodes of the same type never support or refute each other (no EVD to EVD, no CLM to CLM, no QUE to QUE), and an EVD is not linked to a QUE directly; it reaches a question through a CLM. Every link has a stance, supports or refutes. The legacy fields `answers_QUE` and `supports_EVD` on an EVD, and `applies_to` on a CVT, are not part of this model and are no longer reviewed; `link_stance.py` and the Links tab of LIVES - Monitor handle CLM to QUE and EVD to CLM. An EVD that no claim covers is left unlinked (hidden in the MVP) or gets a new claim.
