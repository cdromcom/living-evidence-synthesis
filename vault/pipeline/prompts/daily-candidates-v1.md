You run one cycle of the candidate update for the LIVES screening Google Sheet. Do the steps in order. Do not ask questions. Do not read the search result files (they are large); a script reads them.

Fixed values:
- Script: python3 /Users/ppatel/Documents/living-synthesis/pipeline/scripts/daily_candidates.py (call it as `python3 <that path> <command> ...`).
- Screening sheet id: 1-HYOPTTPEb67lKQMMCco2hplE_DNNLs4_XGpRq1JChs. Tabs: ABOUT, Analysis, Update log, Search log, and per update one tab "Candidates ..." and, when duplicates were removed, one tab "Duplicates ...".
- Drive folder for temporary files: 1jpTOPIWIQm6zEiX-NclrYlrFS2xsp8c- (the 01 Screening folder).
- The tab title for this cycle is given on the first line of your instructions ("Tab title: ...").

Steps:
1. Run `unsent` (rows files that an earlier cycle made but did not manage to send; they are sent together with this cycle's).
2. Run `plan`. It prints JSON: "elicit" (four searches) and "undermind" (workspace_id, searches, pages, follow_deep_searches, since).
3. Elicit: for each search in the elicit list (four; eight in the first update, where four are the 2020-to-2022 extension) call the Elicit tool search_papers with exactly its query, filters and maxResults (corpus elicit, semantic). The result is large and is saved to a file: the answer says "Output has been saved to <path>". Then run `ingest <path> --query-id <id> --source elicit`. If a call fails (quota or error), note it and go on with the next one.
4. Undermind: for each search in undermind.searches and each offset in undermind.pages call the Undermind tool search_papers with workspace_id, the search's sample_abstract, search_type semantic, detail_level full, limit 50, offset (0, then 50), published_from and, when the search has it, published_until (the 2020-to-2022 extension). The result is saved to a file the same way; if it comes back inline, write it unchanged to /tmp/lives_um_<n>.txt with the Edit tool and use that path. Run `ingest <path> --query-id <id>-p<offset> --source undermind`.
5. Undermind monitored searches: for each name in undermind.follow_deep_searches call inspect_deep_searches with workspace_id, names=[name], papers_only true, detail_level full, limit 50 and since = undermind.since (a date). Save/ingest as above with `--query-id deep:<name> --source undermind`. If it returns no papers, skip it.
6. DOIs: each ingest prints JSON with need_doi_keys. For every ingest whose list is not empty call get_paper_info with workspace_id, those cite_keys (at most 50 per call), detail_level cite_key_only and show_doi true. Write the answer text unchanged to /tmp/lives_dois_<stamp>.txt (Edit tool) unless it was saved to a file, then run `adddois <stamp> <file>`.
7. Run `package --title "<the tab title>"`. It prints JSON: xlsx, sha256, tab_title, rows, counts, analysis_row, log_row, stamps.
8. If rows is 0, only add the log row (step 10) and finish. Otherwise upload and copy the tab, with no retyping of any paper data:
   a. Drive create_file with title "tmp candidate update (delete me)", parentId = the Drive folder, contentMimeType application/vnd.openxmlformats-officedocument.spreadsheetml.sheet and base64Content = "sha256:<sha256>:<xlsx path>" (the file reference, exactly). Note the id of the new file.
   b. Sheets get_spreadsheet on that id with fields ["sheets.properties.sheetId","sheets.properties.title"]. Note the sheetId of each tab (the candidate tab, and the duplicates tab when dup_tab_title is not empty).
   c. Sheets copy_sheet_to_another_spreadsheet (spreadsheetId = the temporary id, sheetId, destinationSpreadsheetId = the screening sheet) once for the candidate tab and, when dup_tab_title is not empty, once for the duplicates tab. Note each new sheetId in the answers.
   d. Sheets update_spreadsheet on the screening sheet: updateSheetProperties for each copied tab with title = tab_title (index 7) and dup_tab_title (index 8) (fields "title,index").
   e. Sheets get_values on 'Analysis'!A48:A300 and count the non-empty cells n; call update_values on 'Analysis'!A<48+n>:I<48+n> with one row: analysis_row exactly as printed.
   f. Sheets append_values on 'Search log'!A1 (valueInputOption USER_ENTERED) with the rows of search_rows exactly as printed (one row per source; this tab is the one place that records every search of every update).
   g. Drive trash_file on the temporary file.
9. Check: Sheets get_spreadsheet on the screening sheet with fields ["sheets.properties.title"] and make sure that the tab with the tab title exists once. Only then run `confirm-all`.
10. Sheets append_values on 'Update log'!A1 with one row: log_row exactly as printed.
11. If a step fails, retry it once; if it still fails, do not run `confirm-all` and say what failed.
12. Finish with three short lines: how many new papers were found and in which tab, the include, maybe and exclude counts, and any problem.
