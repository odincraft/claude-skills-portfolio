# Eval results: rodin-learning-auditor

## Triggering (claude-sonnet-5-5, effort medium, 3 runs, 2026-12-08)

- should trigger: 8/10, 8/10, 8/10 (mean 80%, range 80-80%)
- should not trigger: 5/5, 5/5, 5/5 (mean 100%, range 100-100%)

Queries that failed in at least one run:

- (should trigger, failed 3/3) Flashcards or practice problems for this topic? I keep forgetting the formulas.
- (should trigger, failed 3/3) I got 3 of these in a row, give me a harder one.

## Functional tasks (claude-sonnet-5-5, effort medium; LLM grader claude-opus-5-5)

- with_skill: pass rate 96 ± 6% over 3 runs; tokens 909128 ± 231662; time 54 ± 25 s
- baseline: pass rate 96 ± 6% over 3 runs; tokens 560196 ± 85430; time 26 ± 10 s

| Task | With skill (passed/total per run) | Baseline (passed/total per run) |
|---|---|---|
| 1. move on from a secure topic | 3/3, 3/3, 2/3 | 2/3, 3/3, 3/3 |
| 2. full audit | 4/4, 4/4, 4/4 | 4/4, 4/4, 4/4 |
| 3. graded exam post-mortem | 2/2, 2/2, 2/2 | 2/2, 2/2, 2/2 |

Assertions failed with the skill (runs failed out of runs made):

- Task 1: Says the topic is ready to leave and points to where the marks are, leaving the choice to the student (1/3)
