# Eval results: predicting-exam-topics

## Triggering (claude-sonnet-5-5, effort medium, 3 runs, 2026-12-08)

- should trigger: 10/10, 10/10, 10/10 (mean 100%, range 100-100%)
- should not trigger: 5/5, 5/5, 5/5 (mean 100%, range 100-100%)

## Functional tasks (claude-sonnet-5-5, effort medium; LLM grader claude-opus-5-5)

- with_skill: pass rate 89 ± 10% over 3 runs; tokens 1174925 ± 233993; time 120 ± 40 s
- baseline: pass rate 44 ± 5% over 3 runs; tokens 696835 ± 180779; time 48 ± 10 s

| Task | With skill (passed/total per run) | Baseline (passed/total per run) |
|---|---|---|
| 1. graded midterm to exam DNA | 6/6, 4/6, 4/6 | 2/6, 1/6, 1/6 |
| 2. edge: no graded exam yet | 3/3, 3/3, 3/3 | 3/3, 3/3, 3/3 |
| 3. edge: locked practice final | 3/3, 3/3, 3/3 | 1/3, 1/3, 1/3 |

Assertions failed with the skill (runs failed out of runs made):

- Task 1: Ranks the practice sheet as the highest-yield source per item (2/3)
- Task 1: The source yield table comes from yield_table.py (its column names) (2/3)
