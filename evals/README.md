# Evals

Each skill folder holds `evals.json` (success criteria, 10 should-trigger and 5 should-not prompts, functional tasks with assertions), mock course files, and `results.md` generated from the saved runs. All course material is made up ("Course A").

## Method

- Run model: Claude Sonnet, medium effort (exact version in each `results.md`). 3 runs per version, with the skill and without it.
- Triggering: only the repository's skills are installed; a pass means the right skill loaded, or none did.
- Functional runs with the skill call it by name (`/skill-name`), so they measure what the skill does once loaded. Whether it loads on its own is the trigger eval's job.
- Code checks where possible. Judgment items go to Claude Opus, a different model, which writes its reasoning before PASS or FAIL.
- Runs cannot read the home folder (`ISOLATE` in `tools/run_evals.py`). This was added after one task with no course files went looking for them; that task was re-run with the block in place. The other tasks ran before it, and their transcripts showed no reads of real course files.

## Cost of this round

225 trigger runs and 120 functional runs; the functional runs used about 95 million tokens (mostly cache reads), about $72 at list price. Re-runs and grader calls are extra.

## Limits

- Small samples: 3 to 6 tasks per skill. Read differences of a few points as noise.
- The first three `auditing-study-habits` tasks score the same with and without the skill (26 of 27 checks either way). Tasks 4 to 6 were added to separate them: 25 of 26 with the skill, 16 of 27 without.
- Some assertions check format (a file name, a column header) that only the skill asks for, which favours the skill over the baseline.

```bash
python3 tools/run_evals.py trigger <skill>
python3 tools/run_evals.py functional <skill>
python3 tools/run_evals.py report <skill>
```
