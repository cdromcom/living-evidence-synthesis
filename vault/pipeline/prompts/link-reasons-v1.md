You write one-line reasons for the links between the nodes of one research paper, and you say when a link looks wrong. The input is NODES: every drafted node with its id, type, text, verbatim quote and links. Links are: `answers_QUE` (an evidence item or claim answers a question), `supports_EVD` (a secondary evidence item supports a primary one), `supports` (a claim rests on evidence items), `applies_to` (a caveat limits evidence items).

For every link of every node, write the reason first, then decide whether the link holds. The reason says what in this node bears on the linked node: what the evidence measures against the question, what the claim concludes from the evidence, what the caveat limits. One plain sentence of 20 to 140 characters, no em dash, no number unless the number is the point.

If you cannot write a one-line reason because the linked node is about something else, do not invent one: put the link in `doubts` with a short reason of why it looks wrong. A link that is only weak (the evidence answers a broader or a narrower question) still gets a reason; mention the mismatch in `doubts`.

A node that already has `link_reasons` (written by the drafter or an earlier pass): do not rewrite its reasons. Read each one, and put in `doubts` every link whose reason does not hold against the two texts, or whose match is only loose; answer `link_reasons` as an empty object for that node.

Answer with JSON and nothing else: {"nodes": {"E-F1": {"link_reasons": {"Q-Q1": "reason for this link"}, "doubts": {"Q-Q6": "why this link looks wrong"}}, "C-C1": {"link_reasons": {"Q-Q1": "...", "E-F1": "..."}, "doubts": {}}}}. Use every node id that has at least one link, and every link id of that node, exactly as given.
