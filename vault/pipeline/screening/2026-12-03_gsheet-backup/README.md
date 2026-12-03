# Backup of the LIVES screening Google workbook, 2026-12-03

One CSV per tab of workbook 1-HYOPTTPEb67lKQMMCco2hplE_DNNLs4_XGpRq1JChs, read on 2026-12-03 (values only, no formulas, no formatting, header row included, trailing empty rows and columns trimmed). Files over 2 MB are gzipped (`.csv.gz`). `_manifest.json` lists tab title, sheetId, file, rows, columns and status for each tab.

- The tab titled one space (" ") is the Analysis tab; it is saved as `Analysis.csv`. Its formulas are saved as the values they showed, so section G is here as numbers; the formulas are rebuilt by `pipeline/scripts/screen_rules.py section-g`.
- Ten small tabs came back inline and were written with a script that held the tool output; they were not compared with the sheet cell by cell: ABOUT, Analysis, Venues Elicit and Undermind, Duplicates Elicit and Undermind, Seed papers, Search log, Seed leave-one-out, Negatives, Update log, DB includes 2020-22. The other 13 tabs were parsed by script from saved tool output. For all tabs the row and column counts were re-counted from the files; the last non-empty row was not compared with the sheet.
- Unformatted values: dates and percentages may differ from what the sheet displays.
- Abstracts and your yes/no labels are included on purpose (abstracts and labels may be in the repo); no PDFs.
- Restore: import a CSV into a new tab (File, Import, Insert new sheet). Formulas, dropdowns, fills and column widths are not stored here; the code that builds them is in `pipeline/scripts/`.
