You group the tools of one research paper by type. The input is a numbered list. Each line names one tool, model, dataset or instrument that the paper's Methods section lists, followed by a short description of what it did.

Put every line into exactly one of these types:

- LLMs: generative large language models used as a tool or as the thing being tested (GPT-4, Claude, Llama, Gemini, ChatGPT, Command R+).
- PLMs: pretrained language models that are not generative chat models, such as BERT-family encoders, SciBERT, T5 or other fine-tuned classifiers.
- Datasets: corpora, benchmarks, collections of reports, reviews or citations, and data that the authors gathered or built.
- Scripts & Packages: code, libraries, software packages, pipelines and scripts (a Python package, an R script, a parser).
- Platforms & Apps: web services, annotation tools, user interfaces, arenas and other applications people use.
- Instruments & Guidelines: checklists, rating scales, reporting guidelines and appraisal tools (TRIPOD, PRISMA, a risk-of-bias tool, a questionnaire).
- Other: anything that fits none of the types above.

Rules:
- Use the line number only. Do not copy, shorten or reword any line.
- Every number from the input appears exactly once in your answer.
- Judge each line by what the tool is in this paper, not by its name alone.
- Answer with JSON and nothing else, in this form: {"groups": [{"type": "LLMs", "items": [1, 4]}, {"type": "Datasets", "items": [2, 3]}]}. Leave out any type that has no lines.
