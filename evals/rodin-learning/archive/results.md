# Results: rodin-learning and rodin-learning-auditor

Test prompts and assertions: [`evals.json`](evals.json). Each eval runs once on the previous version ("old", a snapshot taken before the changes) and once on the new version. Single runs, so treat small differences as noise. Graded with skill-creator's grader; per-assertion results are in `results-iteration-*.json`.

| Iteration | Date | Evals | Old version | New version | Avg tokens (old / new) | Avg time (old / new) | What changed |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-04 | 1–6 | 28/33 | 33/33 | 141,536 / 151,718 | 166.9 s / 202.9 s | Step-level mistake logging, step drills, setup-only drills, step trainer deliverable |
| 2–3 | 2026-12-04 | 5, 6 | – | – | – | – | Intermediate runs of the new version while fixing; no benchmark saved |
| 4 | 2026-12-04 | 5, 6 (2 assertions added) | 8/15 | 15/15 | 115,660 / 126,346 | 78.7 s / 73.3 s | Stale-record check at session start, shared spoiler tiers across the three rodin skills |

Per eval, iteration 1 (old / new): 1: 6/6 / 6/6 · 2: 5/6 / 6/6 · 3: 5/5 / 5/5 · 4: 5/5 / 5/5 · 5: 4/6 / 6/6 · 6: 3/5 / 5/5.
Per eval, iteration 4 (old / new): 5: 4/8 / 8/8 · 6: 4/7 / 7/7.

The new version used about 7–9% more tokens in both iterations. Which failure led to which rule change is in [`docs/eval-changelog.md`](../../../docs/eval-changelog.md).
