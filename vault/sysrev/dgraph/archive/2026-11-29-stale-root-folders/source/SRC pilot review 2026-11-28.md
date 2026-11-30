---
dg_type: Review index
status: for JP to review, not validated
created: 2026-11-28
---

# SRC pilot pages in the new style (src-write-v3), for JP to review

These four pages are test output of `pipeline/scripts/write_src.py` (GPT-6.2 Sol writes, Gemini 4 Neon judges, scripts check). No person has read them. Each page opens with a Properties table, then ❓ Question, 🔬 Methods, 📊 Findings, 💡 Claim supported, 🚧 Caveats, 📭 Not reported and 🖼️ Grounding (table and figure crops from the PDF). The audit file next to each page lists every flag. Links to nodes under `sysrev/dgraph/caveats/` show as unresolved on purpose: the draft nodes stay in the review sheets until JP validates them.

| Page | Run | Cost (write + judge, batch) | Flags for a human | Judge: supported / partly | Numbers not found in the paper |
| --- | --- | --- | --- | --- | --- |
| [[bougieGenerativeAdversarialReviews2024a]] (rewritten 2026-11-28 from the batch02 run) | 2026-11-27_batch02 | $0.0872 + $0.1262 = $0.213 | 32 (24 citation, 5 judge, 3 number) | 15 / 5 | 3 found only in the extraction |
| [[tyserAIDrivenReviewSystems2024]] (regenerated 2026-11-28 from the saved batch04 answer, no new model call) | 2026-11-27_batch04 | $0.0634 + $0.0894 = $0.153 | 39 (26 citation, 11 number, 1 screenshot) | 17 / 1 | 1 not found, 10 found only in the extraction |
| [[sarolAssessingCitationIntegrity2024]] (written again with a new batch call, 2026-11-28) | 2026-11-27_batch02 | $0.0562 + $0.0939 = $0.150 | 32 (29 citation, 2 judge, 1 quote) | 13 / 2 | none; 4 table crops embedded; writing rules pass |
| [[woelfleBenchmarkingHumanAICollaboration2024]] | 2026-11-27_batch02 | $0.083 + $0.129 = $0.212 | 9 (7 citation, 1 judge, 1 quote) | 18 / 1 | none |

The pages are in `sysrev/dgraph/source/` (since 2026-11-28: [[bougieGenerativeAdversarialReviews2024a]], [[tyserAIDrivenReviewSystems2024]], [[sarolAssessingCitationIntegrity2024]], [[woelfleBenchmarkingHumanAICollaboration2024]]); crops are in `sysrev/dgraph/source/src-attachments/` and audits in `sysrev/dgraph/source/src-audits/<citekey>.audit.json`. Bougie and Sarol were rewritten on 2026-11-28 from the batch02 run with the fixes listed in the Log (the Bougie page now has the Quality appraisal, TRIPOD-LLM and Quality signals sections, 13 table and figure crops, and the writing-rules check passes; the earlier versions are in `pipeline/misc/_backup/src-test-2026-11-28-before-rewrite/`). Tyser's page now has its Quality sections (its vault citekey is found); one table crop (Table 3) could not be made.

Cost note: the earlier Bougie ($0.213) and Tyser ($0.148) figures counted the first judge call only; each paper's Neon judge ran twice, and the page keeps the second answer (Bougie $0.087 write + $0.126 + $0.147 judge calls = $0.360 spent; Tyser $0.063 + $0.085 + $0.089 = $0.238).

How long each page took (rewrites, timed): Bougie write wait 104 s, judge wait 185 s, local checks 26 s, 5.3 minutes in all; Sarol 43 s, 144 s, 8 s, 3.2 minutes in all. Woelfle's write wait was 120 s and Tyser's 187 s (shared with the earlier Bougie batch); their judge waits and local checks were not timed.
