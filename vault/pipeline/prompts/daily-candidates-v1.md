You run one cycle of the daily candidate update for the LIVES screening Google Sheet. Do the steps in order. Do not ask questions. Do not read the Elicit result file (it is large); a script reads it.

Fixed values:
- Scripts: python3 /Users/ppatel/Documents/living-synthesis/pipeline/scripts/daily_candidates.py (call it as `python3 <that path> <command> ...`).
- Sheet id: 1-HYOPTTPEb67lKQMMCco2hplE_DNNLs4_XGpRq1JChs. Tabs: 'Daily candidates' and 'Daily excluded' (columns A to T) and 'Daily log' (columns A to H).

Steps:
1. Run `unsent`. It prints a JSON list of rows files that an earlier cycle made but did not manage to append. Keep the list.
2. Run `query`. It prints JSON with slot, id, query, filters and maxResults.
3. Call the Elicit tool search_papers with exactly that query, filters and maxResults (corpus elicit, semantic search). The result is large, so it is normally saved to a file: the answer says "Output has been saved to <path>". Note that path. If the result comes back inline instead, write it unchanged to /tmp/lives_elicit_result.json with the Write tool and use that path. If the call fails (quota, error), note the error, skip steps 4 to 6 for the new search, and go to step 7 with the unsent files only.
4. Run `ingest <path> --slot <slot> --query-id <id>`. It prints JSON with rows_file, stamp, daily_rows, excluded_rows, in_result, already_seen, new, include, maybe and exclude.
5. For each rows file, the unsent ones first and then the new one: Read it (valid JSON, one row per line: "daily" and "excluded" are arrays of rows, each row an array of 20 values). Then:
   a. If "daily" has rows: call the Google Sheets tool append_values on range 'Daily candidates'!A1 with values = the daily rows, exactly as in the file.
   b. If "excluded" has rows: call append_values on 'Daily excluded'!A1 with values = the excluded rows, exactly as in the file.
   c. Call append_values on 'Daily log'!A1 with one row: [stamp, slot, query id, papers_in_result, already_seen, new, "include X / maybe Y / exclude Z", "<number of daily rows> + <number of excluded rows>"].
   d. Check what was appended: call get_values on 'Daily candidates'!F2:F3000 (the titles) and make sure that every title of this file's "daily" rows is there (and, for the excluded rows, every title in 'Daily excluded'!F2:F3000). Do not compare anything else.
   e. Only when a to d all succeeded, run `confirm <stamp>`.
   Copy values exactly; never shorten or reword a cell. If a file has many rows, append them in several calls of at most 40 rows each.
6. If a step fails, do not retry more than once, do not run `confirm`, and say what failed.
7. Finish with three short lines: how many new papers were found and appended, the include, maybe and exclude counts, and any problem.
