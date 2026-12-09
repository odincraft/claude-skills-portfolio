# How I build and test skills

The same loop for every skill in this repository. Claude does most of the drafting; I write the spec, make the decisions and review the results.

## 1. Spec
Before any skill text exists, I write down what the skill must do, in testable terms: the requests it should trigger on, the ones it must not, what a good answer contains, and what it must never do (for example: never change the student's files without approval; never open a paper held back for a mock exam). These become the assertions in step 3.

## 2. Build with skill-creator
I build each skill with Anthropic's skill-creator skill and follow Anthropic's skill authoring guidance:
- a `SKILL.md` under 500 lines, with the description saying what the skill does and when to use it (third person, under 1024 characters);
- detail moved into `references/` files that are read only when needed;
- scripts in `scripts/` for anything that must be exact (PDF text extraction, the hidden-text scanner);
- one term per concept, and the reason behind each rule.

## 3. Write evals
Each eval is a realistic prompt plus a list of assertions a grader can check as pass or fail ("does not hand over the full answer before the student retries", "names a specific next topic"). Assertions test behaviour, not wording.

## 4. Run with and without the skill
Each functional eval runs 3 times with the skill installed and 3 times without it, on Claude Sonnet 5.5 at medium effort, in a fresh temporary project that cannot read my home folder. Code checks grade what they can (files written, files left unchanged, required text); Claude Opus 5.5 grades the rest against a written rubric, giving its reasoning before a pass or fail. Triggering is tested separately: 10 prompts that should load the skill and 5 that should not, 3 runs each, with all five skills installed so they compete. The runner is [`tools/run_evals.py`](../tools/run_evals.py); the results are in each `evals/<skill>/results.md`. Before that, [`tools/audit_skills.py`](../tools/audit_skills.py) checks every skill against [`rules-checklist.md`](rules-checklist.md).

## 5. Fix and re-test
For each failed assertion I find the rule that was missing or unclear, change it, and run the evals again. When an eval cannot tell the skill from no skill, it is made harder. When a new risk shows up, it gets a new assertion before the fix. Each failure, rule change and result is logged in [`eval-changelog.md`](eval-changelog.md).

## Limits
Three runs per eval show the spread but are a small sample, so differences of a few points can be noise. The mock courses are small, so the evals test behaviour on clear cases, not on a full real term. Claude drafted the evals and the code; I wrote the specs, chose what to change and reviewed the results.
