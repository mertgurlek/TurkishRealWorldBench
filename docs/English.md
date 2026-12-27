# TurkishRealWorldBench · TR100

**v2.4** adds a [14-model comparison and a separate 30-task study](v24.md). Three task-matched examples raised the Kiraz adaptation’s mean from 42.33 with general examples to 70.33. We designed these examples after inspecting initial outcomes. The exploratory scores are separate from the original 13-model benchmark below.


[All 13 models by task](../assets/workflows.svg) · [Audit and sensitivity checks in Turkish](audit.md). The audit reproduced score arithmetic and execution outcomes. Judge disagreements remain. Of 390 tool records, 62 contained blocked actions across 10 scenarios.

## Part II · Single message vs. four turns

All 13 models completed 12 tasks in single-message and four-turn conditions. We scored final code, architectural decisions across the conversation, and compliance at each turn for two editing tasks. Execution metrics are separate from judge scores. Only affected local conversations were retried. The cap and repetition detection changed together.

[13 models](../results/TR100-comparison.csv) · [156 pairs](../results/TR100-156.csv) · [Code metrics](../results/TR100-code-ranking.csv) · [Methods](workflows.md).

## Part I · Text and tools

[Turkish overview](../README.md) · [Leaderboard](../results/leaderboard.csv) · [Full report in Turkish](../reports/Turkce-Asistanlar-TR100.pdf)

In TR100, we compare 10 local models and three low-cost cloud models on Turkish tasks adapted from 71 personal Claude and Codex sessions. The 100 text tasks use two independent prompt forms each. Another 30 scenarios test tool use through a shared JSON interface.

DeepSeek V4.1 Flash 1214 had the highest mean text score (94.83), while GPT-6 Luna led tool use (95.42). Among local models, Turkish Gemma 9B v0.1 led text (74.98) and Qwen3.5 9B led tool use (48.83). The two Bilge variants are community adaptations. Their scores do not describe the base model.

Across 1,300 paired comparisons, switching to structured prompts raised the mean by 2.69 points. Scores rose in 384 pairs, stayed the same in 623 and fell in 293.

Rabia İnci Eryılmaz conducted the statistical analyses.

## What happened after the calculation?

In A05, two valid sales (45 and 100 TL) and a cancelled sale (90 TL) yielded 145 TL. Turkish Gemma 9B v0.1 returned 145 and both valid codes. Kıvılcım Bilge 9B reported 245 TL. Bilge 9B Talimat obtained 145 from the calculator but called it five more times and returned the last error message. The latter two models both scored 30/100 for reading the file.

## Inspect the evidence

- [Text inputs](../data/text.jsonl) combine `context`, two newline characters and either `casual` or `formal`. Start a fresh conversation each time. Keep [rubrics](../data/rubrics.jsonl) hidden from candidates.
- [Tool tasks](../data/tools.jsonl) list the permitted tools. Only A12, A13 and A29 used controlled live web access. The simulator and private traces are excluded.
- [Scores](../results/scores.jsonl) contain ordered criterion grades from Gemini 4 Neon and GPT-6.1 Terra. Model identities were hidden. Identical inputs within the same task instance shared grades. There are 2,898 distinct judge inputs across 2,990 rows.
- Run `python scripts/verify.py` with Python 3.10+ from the repository root to recompute published scores and means offline. The main table uses Neon. Each track is reported separately.

The release supports auditing score arithmetic. It includes [three A05 sales responses and their tool calls](../results/examples.jsonl), with private sessions and private provider logs excluded. The judges were not validated against human labels. Tasks reflect one person's work and may be correlated. Small differences should be interpreted cautiously.


## v2.3.1 · Reuse

[Dataset card](../DATASET_CARD.md) · [License](../LICENSE) · [Run guide](../harness/README.md) · [Visible answers](../results/answers.jsonl) · [Workflow turns](../results/turns.jsonl)

No new model calls or rescoring. Seven public records omit an example address, identifier or external excerpt. Equal weighting of the 71 source sessions changes the cloud leader by only 0.018 points. This sensitivity check also changes the balance between Claude and Codex. The original equal-task scores remain primary.
