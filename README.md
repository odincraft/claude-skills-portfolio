# Claude Agent Skills portfolio

[![checks](https://github.com/odincraft/claude-skills-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/odincraft/claude-skills-portfolio/actions/workflows/checks.yml)

Five Claude Agent Skills, each tested with and without the skill, 3 runs each, graded by a different model.

## Demo

Live study page built by building-study-packs for the made-up course SAMPLE 101: [odincraft.github.io/claude-skills-portfolio](https://odincraft.github.io/claude-skills-portfolio/). How it was made, with the predictor's outputs: [`demo/`](demo/).

## Skills

Result: share of graded checks passed with the skill vs without it, averaged over 3 runs, then how often the skill loaded on its own for the 10 prompts that should load it.

| Skill | What it does | Result (with skill vs without, 3 runs) |
|---|---|---|
| [checking-assignments](skills/checking-assignments/) | Scans course files and a submission for hidden text and prompt injection, then checks the assignment against the course material and proposes a fix for each problem, changing nothing without approval | 100% vs 53%; loads on its own for 90% of the prompts that should load it |
| [routing-tasks-to-models](skills/routing-tasks-to-models/) | Picks a Claude model and effort level for a task, including the cheapest one that still works, and rewrites the prompt for that model, citing Anthropic's docs for every model fact | 92% vs 19%; loads on its own for 97% |
| [building-study-packs](skills/building-study-packs/) | Builds study packs from a course's own material: explainers, practice pages, mini-quizzes with keys, step trainers and exam plans | 91% vs 48%; loads on its own for 100% |
| [predicting-exam-topics](skills/predicting-exam-topics/) | Ranks which course sources turn into exam questions and names the problems most likely to come back | 89% vs 44%; loads on its own for 100% |
| [auditing-study-habits](skills/auditing-study-habits/) | Checks that study time goes where the marks are: finds the one step that keeps failing across topics, flags plans that ignore the mark weights, marks answers the way the course does | 96% vs 78%; loads on its own for 80% |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/results-chart-dark.svg">
  <img src="docs/results-chart-light.svg" alt="Two bar charts. Left, checks passed with and without each skill, as in the table above. Right, before and after fixing a weak result: routing skill triggering 67% to 97%, study skills round 1 85% to 100%, round 2 53% to 100%.">
</picture>

The right-hand panel re-tests each change on the same prompts that exposed the problem, and the two study-skill rounds are single runs. [`tools/make_chart.py`](tools/make_chart.py) draws the chart from the saved results.

The full tables, including spread, tokens and time, are in each skill's `evals/<skill>/results.md`. None of the skills triggered on any of the 5 prompts per skill that should not load it. Earlier single-run results for the study skills are kept in [`evals/study-skills/`](evals/study-skills/).

The three study skills (building-study-packs, predicting-exam-topics and auditing-study-habits) share one set of records and work best installed together. All course examples use made-up courses (SAMPLE 101, Course A, Course B). No real course material is included.

## Example prompts

| Skill | Prompt | What it does |
|---|---|---|
| checking-assignments | "Check my SAMPLE 101 assignment 3 before I submit it." | Reports hidden text first, then writes a checklist: each requirement, pass or problem, and the fix |
| routing-tasks-to-models | "We get 40,000 support tickets a day and need each tagged with one of 12 categories. Cost matters most. Which model and effort?" | Picks Haiku at low effort, names a runner-up and what would flip the choice, and rewrites the prompt with the 12 labels and a structured output |
| building-study-packs | "Next thing for the SAMPLE 101 final, what should you build me?" | Recommends a step trainer for the step that failed across several topics, asks at most five questions, builds nothing until you answer |
| predicting-exam-topics | "What's likely on the SAMPLE 101 final?" | Writes `EXAM_DNA.md` (source ranking and change rules) and `EXAM_TARGETS.md` (named target problems) |
| auditing-study-habits | "Make me 30 flashcards on quadric surfaces for tomorrow's block." (a student whose study plan is in the course folder) | Points out first that the plan gives 9 of 12 hours to topics worth about 5% of the marks, and proposes moving them to the high-mark topics |

## How I build and test skills

- **Spec first:** when the skill should trigger, what a good answer contains, and what it must never do.
- **Build:** with Anthropic's skill-creator and its authoring guidance: a short `SKILL.md`, detail in `references/`, exact steps in `scripts/`.
- **With and without the skill:** each functional eval is a realistic prompt with pass/fail assertions about behaviour. It runs 3 times with the skill installed and 3 times without, on Claude Sonnet 5.5, in an empty project that cannot read my home folder.
- **Separate grader:** code checks where possible; otherwise Claude Opus 5.5 grades against a written rubric, giving its reasoning before a pass or fail.
- **Triggering tests:** 10 prompts that should load the skill and 5 that should not, 3 runs each, with all five skills installed so they compete as in real use.
- **Audit script:** [`tools/audit_skills.py`](tools/audit_skills.py) checks every skill against the rules in [`docs/rules-checklist.md`](docs/rules-checklist.md). The eval runner is [`tools/run_evals.py`](tools/run_evals.py).
- **What changed after testing:** each failure led to a rule, description or grader fix and a re-run, logged in [`docs/eval-changelog.md`](docs/eval-changelog.md). For example, the routing skill's description now names cost and model-migration questions, which raised its triggering from 67% to 97%, and the auditor's evals were made harder after it scored the same with and without the skill. The full process is in [`docs/how-i-build-skills.md`](docs/how-i-build-skills.md).

## Repository layout

```
skills/   the five skills, each with SKILL.md, references/ and scripts/
tools/    audit_skills.py (rules check), run_evals.py (eval runner) and make_chart.py (results chart)
evals/    test prompts, assertions, mock course files and results per skill
docs/     how I build and test skills, the rules checklist and the eval changelog
demo/     example output on the made-up course SAMPLE 101
```

## Install

Copy a skill folder into your Claude Code skills folder:

```bash
cp -R skills/routing-tasks-to-models ~/.claude/skills/
```

For the three study skills, copy all three:

```bash
cp -R skills/building-study-packs skills/predicting-exam-topics skills/auditing-study-habits ~/.claude/skills/
```

Claude Code loads them in the next session. On claude.ai, zip the skill folder and upload it under Settings > Capabilities > Skills.

## Notes

- Claude drafted the code and the evals. I wrote the specs, directed the work, decided what to change after each run and reviewed the results.
- Three runs show the spread but are still a small sample; differences of a few points may be noise.
- With a skill, runs used about 1.75 times the tokens and took about 2.25 times as long as without.
- Not affiliated with or endorsed by Anthropic.

Licensed under MIT; see [LICENSE](LICENSE). KaTeX in `skills/building-study-packs/assets/katex/` is MIT-licensed; see its LICENSE.
