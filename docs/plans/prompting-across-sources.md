# Plan: Prompting across sources, for every included paper

Status (2026-12-21): JP approved the run on the 33 current sources only, within about USD 5 to 10. The script is
`vault/pipeline/scripts/prompt_tactics.py`; it needs the model keys in `~/.config/lives-ai-raters/.env`, so it runs on
JP's machine. `--estimate` gave about USD 2.80 at list prices for all 33 (inputs are about 3,600 tokens per paper, far
under the 15,000 to 25,000 first assumed). The run stops, writing nothing, if it passes `--cap` (USD 10).
The Prompts page switches from the hand coding to `lib/promptTactics.generated.json` once that file covers every
current source.

## Where it stands

The Prompts page (`/prompts`) reads `lib/promptTactics.ts`: 27 sources of the first corpus, coded by hand on 11 tactics,
with the quoted prompts. Only 4 of them are among the 33 sources in the current graph. The other 23 are also from 2023
on, but they were retired when the corpus was extracted again.

## What each paper needs

For each SRC page: the 11 tactics (zero-, one- and few-shot; input or output type iterated; role playing; detailed
procedure; iterations; temperature; reasoning model; retrieval), each coded **used / not used or not reported**, with
the verbatim quote and page that support "used". Also the sampling temperature, if reported, and the full prompt where
the PDF prints one.

## How the pipeline would fill it

1. **Inputs already on hand.** Every SRC page carries TRIPOD-LLM rows 9a (prompt), 6c (inference settings) and 6d
   (output) with quotes and pages, and the Methods text is in the PIRD-OT record. No new PDF reading is needed for most
   papers.
2. **Code.** A new `prompt_tactics.py` (Module Q pattern) asks two raters, Gemini 4 Neon and Claude Opus 5.5 at medium
   effort, to code the 11 tactics from those rows and Methods. Each "used" must cite a quote that PyMuPDF finds in the
   PDF; a quote not found becomes "not reported".
3. **Settle.** GPT-6.2 Sol settles the tactics where the two raters differ. All three answers are logged to the
   benchmark sheet, as the quality signals are.
4. **Check.** JP spot-checks 3 papers per batch in the review sheet; an error stops the batch, as in spot check A.
5. **Publish.** The script writes `lib/promptTactics.generated.json`, and the page reads it in place of the
   hand-coded file. `build-graph.mjs` warns about any SRC without a coding. Every new batch is coded in the same run, so
   the page stays current.

## Effort and cost

- Build: about a day (script, prompt, JSON schema, page wiring, the warning) plus a pilot on 5 papers to compare with
  the hand coding.
- Run on the 33 current sources: roughly USD 5 to 10, from Tools-and-Models.md prices (Neon $3/$15, Opus $4/$20,
  Sol $2/$10 per million tokens) and an assumed 15,000 to 25,000 input tokens per paper per rater. Batch pricing
  halves it. This is an estimate, not a quote.
- JP's time: the pilot comparison (about 30 minutes) and spot checks (about 10 minutes per batch).

## Decision for JP

Should the page cover only the 33 current sources, or also keep the 23 retired first-corpus sources (all 2023 or
later) with a mark that they are not in the graph?
