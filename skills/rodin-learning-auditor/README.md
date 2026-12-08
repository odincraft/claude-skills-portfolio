# rodin-learning-auditor

Audits how Claude teaches and how the student studies, so study time turns into exam marks. It checks time against marks, finds the one step that keeps failing across topics and switches to a drill on it, says when to move on from a topic already known or worth too few marks, and checks at session start that its records are current. Part of the rodin trio.

**Install:** `cp -R skills/rodin-learning-auditor ~/.claude/skills/`

**Example:** "Got 3 Lagrange problems right in a row, give me a harder one."
→ Says the topic is ready to leave, marks it for a recheck another day, names the higher-marks topic to do next, and leaves the student the final say.

Evals: [`evals/rodin-trio/`](../../evals/rodin-trio/): 15/15 vs 8/15 for the previous version (single run).
