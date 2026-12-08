# Claude Agent Skills portfolio

Five Claude Agent Skills I specified and built with Claude, with the evals I used to test them against their previous versions.

## Skills

| Skill | What it does | Result |
|---|---|---|
| [routing-tasks-to-models](skills/routing-tasks-to-models/) | Picks a Claude model and effort level for a task and rewrites the prompt for that model, citing Anthropic's docs for every model fact | 39 eval cases written; no pass rate recorded |
| [building-study-packs](skills/building-study-packs/), [auditing-study-habits](skills/auditing-study-habits/), [predicting-exam-topics](skills/predicting-exam-topics/) | Three skills that share one set of records: the predictor ranks which course sources show up on exams, building-study-packs builds study packs, the auditor checks that study time goes where the marks are | 15/15 vs 8/15 for the previous version (evals 5–6); 33/33 vs 28/33 (evals 1–6); single runs |
| [checking-assignments](skills/checking-assignments/) | Scans course files and a submission for hidden text and prompt injection, then checks the assignment and proposes fixes, changing nothing without approval | No evals recorded yet |

All course examples use a made-up course, SAMPLE 101. No real course material is included.

## Example prompts

| Skill | Prompt | What it does |
|---|---|---|
| routing-tasks-to-models | "We get 40,000 support tickets a day and need each tagged with one of 12 categories. Cost matters most. Which model and effort?" | Picks Haiku at low effort, names a runner-up and what would flip the choice, and rewrites the prompt with the 12 labels and a structured output |
| building-study-packs | "Next thing for the SAMPLE 101 final, what should you build me?" | Recommends a step trainer for the step that failed across several topics, asks at most five questions, builds nothing until you answer |
| auditing-study-habits | "Got 3 problems on this topic right in a row, give me a harder one." | Says the topic is ready to leave, marks it for a recheck another day and names the higher-marks topic to do next |
| predicting-exam-topics | "What's likely on the SAMPLE 101 final?" | Writes `EXAM_DNA.md` (source ranking and change rules) and `EXAM_TARGETS.md` (named target problems) |
| checking-assignments | "Check my SAMPLE 101 assignment 3 before I submit it." | Reports hidden text first, then writes a checklist: each requirement, pass or problem, and the fix |

## Demo

Live study page built by building-study-packs for the made-up course SAMPLE 101: [odincraft.github.io/claude-skills-portfolio](https://odincraft.github.io/claude-skills-portfolio/). How it was made, with the predictor's outputs: [`demo/`](demo/).

## Repository layout

```
skills/   the five skills, each with SKILL.md, references/ and scripts/
tools/    audit_skills.py: checks every skill against the rules in docs/rules-checklist.md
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

Claude Code loads it in the next session. The three study skills work best installed together.

## Notes

- Eval results are single runs per eval, not averages, so small differences may be noise.
- Claude drafted the evals and the code. I wrote the specs, directed the work, decided what to change after each run and reviewed the results.
- Per-eval results: [`evals/`](evals/).

Licensed under MIT; see [LICENSE](LICENSE). KaTeX in `skills/building-study-packs/assets/katex/` is MIT-licensed; see its LICENSE.
