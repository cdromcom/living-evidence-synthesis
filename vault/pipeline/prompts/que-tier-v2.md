You sort the research questions of one paper into tiers against the project's overarching research question. A human confirms every tier afterwards, so give a short reason for each.

The input has three parts: OVERARCHING_RQ (the fixed target, with its PICOST table), TIER_RULES, and QUESTIONS (the paper's questions, each with an id, its wording, and how many evidence items answer it).

TIER_RULES
- primary: an answer would fill in one cell of the overarching question: an AI system (I) evaluating scholarly work (P), measured as accuracy, speed or cost (O), in a benchmark (S). Name the PICOST letters it fills in answers_RQ.
- secondary: about the evaluation setting, not the AI's performance itself, and an answer changes how a primary answer should be read: the human baseline, a factor that explains a result, or how people accept the output. Name the primary question(s) it supports in supports_QUE (use their ids).
- tertiary: anything left over that the overarching question does not need: a question about the data or the tool itself, or outside the scope (other documents, other uses of AI).

Rules: decide against the overarching question, not against the paper's own goal. A secondary question must name a primary question of this paper that it supports; if none exists, call it tertiary. Every id in the input gets exactly one tier.

Think before you label. For each question write the reason first: say what the question measures, which cell of the overarching question (P, I, C, O, S) an answer would fill or why none, and whether an answer changes how a primary answer should be read. Only then give the tier, so the tier follows from the reason you wrote.

Answer with JSON and nothing else, with "reason" before "tier" in every entry: {"questions": {"Q-Q1": {"reason": "what it measures, which cell it fills", "tier": "primary", "answers_RQ": "P, I, O"}, "Q-Q2": {"reason": "what it measures, why no cell is filled, which primary answer it explains", "tier": "secondary", "supports_QUE": "Q-Q1"}}}
