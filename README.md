# Claude Agent Skills portfolio

Five Claude Agent Skills I specified and built with Claude, with the evals I used to test them against their previous versions.

## Skills

| Skill | What it does | Result |
|---|---|---|
| [routing-tasks-to-models](skills/routing-tasks-to-models/) | Picks a Claude model and effort level for a task and rewrites the prompt for that model, citing Anthropic's docs for every model fact | 39 eval cases written; no pass rate recorded |
| [rodin-learning](skills/rodin-learning/), [rodin-learning-auditor](skills/rodin-learning-auditor/), [rodin-exam-predictor](skills/rodin-exam-predictor/) | Three skills that share one set of records: the predictor ranks which course sources show up on exams, rodin-learning builds study packs, the auditor checks that study time goes where the marks are | 15/15 vs 8/15 for the previous version (evals 5–6); 33/33 vs 28/33 (evals 1–6); single runs |
| [rodin-assignment-checker](skills/rodin-assignment-checker/) | Scans course files and a submission for hidden text and prompt injection, then checks the assignment and proposes fixes, changing nothing without approval | No evals recorded yet |

All course examples use a made-up course, SAMPLE 101. No real course material is included.

## Demo

Live study page built by rodin-learning for the made-up course SAMPLE 101: [odincraft.github.io/claude-skills-portfolio](https://odincraft.github.io/claude-skills-portfolio/). How it was made, with the predictor's outputs: [`demo/`](demo/).

## Repository layout

```
skills/   the five skills, each with SKILL.md, references/, scripts/ and a short README
evals/    test prompts, assertions and results per skill
docs/     how I build and test skills, and the eval changelog
demo/     example output on the made-up course SAMPLE 101
```

## How I build and test skills

- I write a spec first: when the skill should trigger, what a good answer contains, and what it must never do.
- I build with Anthropic's skill-creator and follow its authoring guidance: a short `SKILL.md`, detail in `references/`, exact steps in `scripts/`.
- Each eval is a realistic prompt plus pass/fail assertions about behaviour.
- Every eval runs on the previous version and the new one, and I compare pass rate, tokens and time.
- Each failure leads to a specific rule change, then a re-run. The log is in [`docs/eval-changelog.md`](docs/eval-changelog.md); the full process is in [`docs/how-i-build-skills.md`](docs/how-i-build-skills.md).

## Install

Copy a skill folder into your Claude Code skills folder:

```bash
cp -R skills/routing-tasks-to-models ~/.claude/skills/
```

Claude Code loads it in the next session. The three rodin learning skills work best installed together.

## Notes

- Eval results are single runs per eval, not averages, so small differences may be noise.
- Claude drafted the evals and the code. I wrote the specs, directed the work, decided what to change after each run and reviewed the results.
- Per-eval results: [`evals/`](evals/).

Licensed under MIT; see [LICENSE](LICENSE).
