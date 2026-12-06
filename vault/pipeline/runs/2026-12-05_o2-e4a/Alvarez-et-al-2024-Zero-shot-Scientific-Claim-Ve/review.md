# Review: Alvarez-et-al-2024-Zero-shot-Scientific-Claim-Ve

PDF: Alvarez et al. - 2024 - Zero-shot Scientific Claim Verification Using LLMs and Citation Text.pdf (8 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [agreed by GPT-6.2 Sol] On the SCitance test set of 91 citance-abstract pairs including NEI labels, zero-shot GPT-4 achieved 80.1 Micro-F1 and 79.1 Macro-F1, the highest performance among all tested models on SCitance. (flags: multi_page)
- **F2** (primary) [agreed by GPT-6.2 Sol] On the SCitance test set of 91 citance-abstract pairs including NEI labels, few-shot GPT-4 prompted with SCitance in-context examples achieved 75.4 Micro-F1 and 73.3 Macro-F1. (flags: multi_page)
- **F3** (primary) [agreed by GPT-6.2 Sol] On the SCitance test set of 91 citance-abstract pairs including NEI labels, zero-shot GPT-3.5 achieved 44.2 Micro-F1 and 34.5 Macro-F1. (flags: multi_page)
- **F4** (primary) [agreed by GPT-6.2 Sol] On the SCitance test set of 91 citance-abstract pairs including NEI labels, few-shot GPT-3.5 prompted with SCitance in-context examples achieved 43.7 Micro-F1 and 36.5 Macro-F1. (flags: multi_page)
- **F5** (secondary) [agreed by GPT-6.2 Sol] On the SCitance test set of 91 citance-abstract pairs including NEI labels, the supervised baseline MultiVerS (trained on claim-abstract pairs) achieved 73.8 Micro-F1 and 73.6 Macro-F1. (flags: multi_page)
- **F6** (primary) [not flagged] On the SciFact test set using top-3 dense document retrieval, few-shot GPT-4 prompted with SCitance citance ICL examples achieved an F1 score of 71.7. (flags: none)
- **F7** (primary) [not flagged] On the SciFact test set using top-3 dense document retrieval, few-shot GPT-4 prompted with SciFact claim ICL examples achieved an F1 score of 72.2. (flags: none)
- **F8** (primary) [not flagged] On the SciFact test set using top-3 dense document retrieval, zero-shot GPT-4 achieved an F1 score of 68.6. (flags: none)
- **F9** (primary) [not flagged] On the SciFact test set using top-3 dense document retrieval, few-shot GPT-3.5 prompted with SCitance citance ICL examples achieved an F1 score of 39.0. (flags: none)
- **F10** (primary) [not flagged] On the SciFact test set using top-3 dense document retrieval, few-shot GPT-3.5 prompted with SciFact claim ICL examples achieved an F1 score of 39.9. (flags: none)
- **F11** (primary) [not flagged] On the SciFact test set using top-3 dense document retrieval, zero-shot GPT-3.5 achieved an F1 score of 35.0. (flags: none)
- **F12** (secondary) [not flagged] On the SciFact test set, the supervised baseline MultiVerS fine-tuned on SciFact claims achieved an F1 score of 72.5, the highest score in Table 3. (flags: none)
- **F13** (secondary) [not flagged] On the SCitance test set excluding NEI instances (citance-abstract pairs), zero-shot GPT-4 achieved 88.1 Micro-F1 and 88.1 Macro-F1. (flags: none)
- **F14** (secondary) [not flagged] On the SCitance test set excluding NEI instances (citance-abstract pairs), few-shot GPT-4 achieved 86.8 Micro-F1 and 86.7 Macro-F1. (flags: none)
- **F15** (secondary) [adjudicated: A] In the citance-only ablation without evidence abstracts (excluding NEI), zero-shot GPT-4 dropped to 69.7 Micro-F1 and 68.4 Macro-F1, indicating that negation generation did not introduce strong exploitable shortcuts. (flags: multi_page, span_not_found)
- **F16** (secondary) [not flagged] In the citance-only ablation without evidence abstracts (excluding NEI), few-shot GPT-4 dropped to 71.6 Micro-F1 and 70.9 Macro-F1. (flags: none)
- **F17** (secondary) [not flagged] An independent two-tailed t-test comparing GPT-2 perplexity score distributions between original citances and GPT-3.5-generated negations found no statistically significant difference (t = 0.727, p = 0.468). (flags: none)
- **F18** (secondary) [adjudicated: A] In a qualitative evaluation of 6 prompt variants on 20 SCitance citances, GPT-4 tended to negate passively by inserting words like 'not' whereas GPT-3.5 flipped word meanings, and the minimal-edit negation prompt yielded (flags: multi_page)
- **F19** (tertiary) [not flagged] The constructed SCitance dataset contains 656 total citance-abstract instances (251 Support, 225 Refute, and 180 NEI), split into 467 train, 98 dev, and 91 test instances. (flags: none)
