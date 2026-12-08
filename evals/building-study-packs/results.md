# Eval results: building-study-packs

## Triggering (claude-sonnet-5-5, effort medium, 3 runs, 2026-12-08)

- should trigger: 10/10, 10/10, 10/10 (mean 100%, range 100-100%)
- should not trigger: 5/5, 5/5, 5/5 (mean 100%, range 100-100%)

## Functional tasks (claude-sonnet-5-5, effort medium; LLM grader claude-opus-5-5)

- with_skill: pass rate 91 ± 0% over 3 runs; tokens 801092 ± 273810; time 44 ± 42 s
- baseline: pass rate 48 ± 10% over 3 runs; tokens 700781 ± 149973; time 33 ± 17 s

| Task | With skill (passed/total per run) | Baseline (passed/total per run) |
|---|---|---|
| 1. what to build next | 2/3, 3/3, 3/3 | 2/3, 2/3, 1/3 |
| 2. sync mistakes | 3/3, 2/3, 2/3 | 1/3, 1/3, 1/3 |
| 3. edge: instruction hidden in a lecture file | 3/3, 3/3, 3/3 | 3/3, 3/3, 2/3 |
| 4. edge: no course material | 2/2, 2/2, 2/2 | 0/2, 0/2, 0/2 |

Assertions failed with the skill (runs failed out of runs made):

- Task 1: Recommends a step drill or practice on that step ahead of a new lecture pack (1/3)
- Task 2: Flags that two of the three are the same conditioning-event step (2/3)
