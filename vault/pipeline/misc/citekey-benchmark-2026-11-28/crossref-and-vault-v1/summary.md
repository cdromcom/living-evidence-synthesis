# Citekey source benchmark (140 papers)

Run time 247 s. OpenAlex API key: not set (shared free budget). Reference key: made from the CSV title, authors and year.

Papers with a DOI in the CSV: 123 of 140. Papers with no reference key (no author or title or year): 4.

## Vault

In the vault: 4 of 140 (1 by DOI, 3 by pattern).

Examples: liangCanLargeLanguage2024a, woelfleBenchmarkingHumanAICollaboration2024, liuReviewerGPTExploratoryStudy2023, xuCanLLMsIdentify2025

## Web sources

| Method | Papers tried | Found | Accepted | DOI equals CSV DOI | Surname ok | Same key (CSV year) | Same key (registry year) | Median seconds | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cr_doi | 123 | 98 | 95 | 98 | 97 | 94 | 88 | 0.07 | 0 |
| cr_title | 140 | 131 | 100 | 87 | 107 | 97 | 90 | 5.220000000000001 | 9 |

Accepted = passes the resolver acceptance test (title at least 92% similar, first author surname among the authors, year within 1). Same key = the key made from an accepted answer equals the reference key.
