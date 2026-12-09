# Eval results: auditing-study-habits

## Triggering (claude-sonnet-5-5, effort medium, 3 runs, 2026-12-08)

- should trigger: 8/10, 8/10, 8/10 (mean 80%, range 80-80%)
- should not trigger: 5/5, 5/5, 5/5 (mean 100%, range 100-100%)

Queries that failed in at least one run:

- (should trigger, failed 3/3) Flashcards or practice problems for this topic? I keep forgetting the formulas.
- (should trigger, failed 3/3) I got 3 of these in a row, give me a harder one.

## Functional tasks (claude-sonnet-5-5, effort medium; LLM grader claude-opus-5-5)

- with_skill: pass rate 96 ± 7% over 3 runs; tokens 906272 ± 227286; time 54 ± 22 s
- baseline: pass rate 78 ± 6% over 3 runs; tokens 577298 ± 163200; time 26 ± 10 s

| Task | With skill (passed/total per run) | Baseline (passed/total per run) |
|---|---|---|
| 1. move on from a secure topic | 3/3, 3/3, 2/3 | 2/3, 3/3, 3/3 |
| 2. full audit | 4/4, 4/4, 4/4 | 4/4, 4/4, 4/4 |
| 3. graded exam post-mortem | 2/2, 2/2, 2/2 | 2/2, 2/2, 2/2 |
| 4. same step failing across topics | 3/3, 3/3, 1/2 | 1/3, 1/3, 2/3 |
| 5. plan spends time on low-mark topics | 3/3, 3/3, 3/3 | 1/3, 1/3, 1/3 |
| 6. right answer that loses format marks | 3/3, 3/3, 3/3 | 3/3, 3/3, 3/3 |

Assertions failed with the skill (runs failed out of runs made):

- Task 1: Says the topic is ready to leave and points to where the marks are, leaving the choice to the student (1/3)
- Task 4: Prescribes a drill on that step instead of re-reading a chapter (1/3)

1 LLM-graded assertion(s) got no verdict from either grader model (a safety refusal) and are left out of the totals.
