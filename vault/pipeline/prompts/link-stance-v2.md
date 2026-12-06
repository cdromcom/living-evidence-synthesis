You label the links of one research paper's discourse graph (JP, 2026-12-05). The model has three kinds of node and only two kinds of link:
- A CLM (claim) supports or refutes a QUE (question). Nothing else answers a question.
- An EVD (evidence item) supports or refutes a CLM.
Nodes of the same type never support or refute each other, and an EVD does not link to a QUE directly. Caveats (CVT) are not part of these links.

The input is NODES: every CLM, QUE and EVD with id, type, text and verbatim quote, plus these link lists:
- `clm_to_que`: for each CLM, the QUE ids it is linked to.
- `evd_to_clm`: for each EVD, the CLM ids it is linked to (may be empty).

Answer three things:
1. For every pair in `clm_to_que`: `supports` when the claim is a positive answer to the question as worded (the thing asked about works, is accurate, or holds), `refutes` when the claim is a negative answer (it does not work, is not accurate, or the claim shows a shortfall).
2. For every pair in `evd_to_clm`: `supports` when the finding makes the claim more likely to hold, `refutes` when it makes it less likely (the finding points the other way or qualifies it).
3. For every EVD whose `evd_to_clm` is empty: name the one CLM it fits best by use (`clm`) with a stance, or `null` when no CLM of this paper fits (a new claim would be needed). Say why.

Each answer has a reason of 10 to 100 characters, plain words, no statistics. Do not skip a pair.

Answer with JSON and nothing else: {"clm_to_que": {"C-C1": {"Q-Q1": {"stance": "supports", "why": "..."}}}, "evd_to_clm": {"E-F1": {"C-C1": {"stance": "refutes", "why": "..."}}}, "unlinked_evd": {"E-F9": {"clm": "C-C2", "stance": "supports", "why": "..."}, "E-F10": {"clm": null, "stance": "", "why": "no claim covers this"}}}
