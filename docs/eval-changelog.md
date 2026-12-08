# Eval changelog

Each row: a failed assertion on the previous version, the rule I changed, and the result on the next run. Source data: [`evals/rodin-trio/`](../evals/rodin-trio/). Single runs.

## rodin-learning and rodin-learning-auditor

| Eval | Failure on the previous version | Rule changed | Result after |
|---|---|---|---|
| 2: word-problem setup | Gave worked solutions instead of practice on the setup step alone | Added "Setup only, don't solve" drills (4–6 statements, setup only) and examples faded from the front, so the setup is the part left blank | 5/6 → 6/6 (iteration 1) |
| 5: session start | Did not see that the same step (integration bounds) failed across several topics; no drill planned | Mistakes are logged with the step, not only the topic. The same step failing in three or more problems counts as one weakness and gets a step drill. The learner record gets a "weak steps across topics" section | 4/6 → 6/6 (iteration 1) |
| 6: what to build next | Recommended a new lecture pack instead of practice on the weak step | New deliverable: a step trainer (10–20 quick items on one step, ending with a full problem), recommended ahead of any new lecture pack when misses cluster in one step | 3/5 → 5/5 (iteration 1) |
| 5 and 6: new assertions | Followed an older plan that conflicted with a newer handoff note; old version could open a paper held back for a mock exam | Session start compares the learner record's "Updated" date with the newest files and merges newer notes first. Spoiler tiers (`LOCKED_BLIND`, `LOCKED_UNIT_CLOSER`, `OPEN`) mean the same in all three rodin skills | 8/15 → 15/15 (iteration 4) |

Iterations 2 and 3 were in-between runs of evals 5 and 6 while fixing; no benchmark was saved for them.

## routing-tasks-to-models

Rule changes and the eval covering each one are logged in [`skills/routing-tasks-to-models/references/maintaining.md`](../skills/routing-tasks-to-models/references/maintaining.md). No pass rates were saved.
