# Citekey source benchmark (140 papers)

Run time 625 s. OpenAlex API key: set. Reference key: made from the CSV title, authors and year.

Papers with a DOI in the CSV: 123 of 140. Papers with no reference key (no author or title or year): 4.

## Web sources

| Method | Papers tried | Found | Accepted | DOI equals CSV DOI | Surname ok | Same key (CSV year) | Same key (registry year) | Median seconds | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ax_id | 32 | 26 | 25 | 22 | 25 | 24 | 24 | 3.285 | 6 |
| dc_doi | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 0.43 | 0 |
| ax_title | 140 | 31 | 31 | 20 | 31 | 31 | 31 | 3.28 | 31 |

Accepted = passes the resolver acceptance test (title at least 92% similar, first author surname among the authors, year within 1). Same key = the key made from an accepted answer equals the reference key.
