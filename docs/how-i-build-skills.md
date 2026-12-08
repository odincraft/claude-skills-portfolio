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

## 4. Run against the previous version
Every eval runs on the previous version (a snapshot) and on the new one, and the grader scores each assertion. The comparison shows whether a change helped and what it cost in tokens and time.

## 5. Fix and re-test
For each failed assertion I find the rule that was missing or unclear, change it, and run the evals again. When a new risk shows up, it gets a new assertion before the fix. Each failure, rule change and result is logged in [`eval-changelog.md`](eval-changelog.md).

## Limits
Runs are single runs per eval, not averages over several runs, so small differences can be noise. Claude drafted the evals and the code; I wrote the specs, chose what to change and reviewed the results.
