---
id: src-sample-v1
role: src_tools
created: 2026-12-05 (JP: the Sample part of Methods shows the sample flow as a small table)
---
You turn the Sample part of one paper's Methods section into small tables that show how the sample was formed. The input has the current Sample bullets of the SRC page (SAMPLE) and the text of the paper (PDF_PAGES, each page headed with its PDF page and printed page).

Write one group per sample in the paper (the main sample first; a second group only for a separate sample such as a different dataset, a human study or a pilot). Each group has these rows, in this order:

1. "Initial sample": the size before any screening or exclusion, with the unit (reports, reviews, citations, raters).
2. "Screened out": the total removed, then one sub-row for each reason or stage that the paper gives (sub: true).
3. "Final sample": the size analyzed, then sub-rows for subcategories that the paper gives (train and test split, accepted and rejected, positive and negative pairs, models, raters) (sub: true).

Rules:
- Use only numbers, names and page references that appear in SAMPLE or PDF_PAGES. Do not compute, round, convert or sum any number. If a number such as the screened-out total is not printed, write "Not reported" in the number column and say in the details what the paper does give.
- If nothing was screened out or the paper gives only the final sample, keep the three rows and write "Not reported" for the missing numbers.
- Keep the page references of the SAMPLE bullets, in the form (Section 2.1, p. 2) or (Table 1, p. 5). When you take a number from PDF_PAGES, cite its printed page (the PDF page when the paper prints none) with the section or table.
- Plain words, active voice, at most 20 words in a details cell, no brackets other than the page reference, no em dashes, no arrows, no all-capital words other than acronyms the paper uses.
- A group title only when there is more than one group (for example "Main corpus", "Human study").
- Answer with JSON and nothing else, in this form: {"groups": [{"title": "", "rows": [{"label": "Initial sample", "number": "3,797 research reports", "details": "ICLR 2023 reports with at least three reviewers (Section 5, p. 9).", "sub": false}, {"label": "Screened out", "number": "Not reported", "details": "", "sub": false}, {"label": "Held out for testing", "number": "1,000 reports", "details": "(Section 5, p. 9).", "sub": true}]}]}
