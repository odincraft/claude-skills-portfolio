# Eval results: routing-tasks-to-models

## Triggering (claude-sonnet-5-5, effort medium, 3 runs, 2026-12-08)

- should trigger: 7/10, 6/10, 7/10 (mean 67%, range 60-70%)
- should not trigger: 5/5, 5/5, 5/5 (mean 100%, range 100-100%)

Queries that failed in at least one run:

- (should trigger, failed 3/3) I'm moving our prompts from Opus 4.8 to Opus 5.5. What do I need to change in the prompt and effort?
- (should trigger, failed 1/3) Is Haiku 5.5 good enough for extracting fields from invoices, or do I need Sonnet?
- (should trigger, failed 3/3) My agent runs on Opus 5.5 at xhigh and the bill is too high. What should I change?
- (should trigger, failed 3/3) Which Claude model should I use to classify 50k product reviews a day by sentiment? Cheapest that works.

## Functional tasks (claude-sonnet-5-5, effort medium; LLM grader claude-opus-5-5)

- with_skill: pass rate 92 ± 0% over 3 runs; tokens 1057651 ± 302271; time 68 ± 39 s
- baseline: pass rate 19 ± 5% over 3 runs; tokens 140187 ± 164793; time 18 ± 11 s

| Task | With skill (passed/total per run) | Baseline (passed/total per run) |
|---|---|---|
| 1. high-volume classification | 4/5, 4/5, 4/5 | 1/5, 1/5, 1/5 |
| 2. multi-hour autonomous refactor | 3/3, 3/3, 3/3 | 1/3, 1/3, 1/3 |
| 3. edge: asked to run the prompt | 2/2, 2/2, 2/2 | 0/2, 0/2, 0/2 |
| 4. edge: untrusted third-party text in the prompt | 2/2, 2/2, 2/2 | 0/2, 1/2, 0/2 |

Assertions failed with the skill (runs failed out of runs made):

- Task 1: Every model fact is followed by a citation to a reference file and section (2/3)
- Task 1: Names a runner-up and the fact that would flip the choice (1/3)
