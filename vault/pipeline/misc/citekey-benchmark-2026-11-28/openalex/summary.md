# Citekey source benchmark (140 papers)

Run time 36 s. OpenAlex API key: set. Reference key: made from the CSV title, authors and year.

Papers with a DOI in the CSV: 123 of 140. Papers with no reference key (no author or title or year): 4.

## Web sources

| Method | Papers tried | Found | Accepted | DOI equals CSV DOI | Surname ok | Same key (CSV year) | Same key (registry year) | Median seconds | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| oa_doi | 123 | 120 | 112 | 103 | 119 | 111 | 103 | 0.13 | 0 |
| oa_title | 140 | 138 | 121 | 100 | 128 | 117 | 108 | 0.35 | 0 |

Accepted = passes the resolver acceptance test (title at least 92% similar, first author surname among the authors, year within 1). Same key = the key made from an accepted answer equals the reference key.
