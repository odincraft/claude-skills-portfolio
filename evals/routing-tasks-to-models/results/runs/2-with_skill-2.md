# Eval 2 (multi-hour autonomous refactor), with_skill, run 2

Skills invoked: none. Files written: none.

## Final message

Task read: agentic coding migration; D2 (inferred: multi-file systems engineering) H2 (from "a few hours") A3 (stated: autonomous) Q0 (inferred: "every test green" is a mechanical check) T2 (inferred: a migration) = 9; P0 V0 (missing, counted as 0); text; no current model. Missing: the test command, how much of the code the tests cover, and whether your harness compacts context.
Model: Claude Opus 5.5 (`claude-opus-5-5`). A score of 9 is the Opus band, and no override rule applies. [model-facts.md > 1. Current lineup; decision-matrix.md > 3, 4]
Effort: `medium`, Opus 5.5's start level. No signal moves it, and I'd only sweep `high` on your repo if you see a measured gain. [routing-and-effort.md > 5. Effort by model; decision-matrix.md > 5]
Runner-up: Claude Fable 5.1 at `high`. Flips if Opus 5.5 at `xhigh` or `max` still falls short on your repo (effort names differ across models). [routing-and-effort.md > 1, 3]
Confidence: high. D, H, Q and T are inferred, but a one-point change keeps the score inside the Opus band. The Opus row names two levels for this task, `low` for checkable work and `high` or `xhigh` for long-horizon coding, so I kept the start level and left the others as sweeps.
Master prompt:
```text
You are migrating a TypeScript monorepo's server from Express to Fastify.

<context>
Repo: [where the repo is]
Packages or apps that contain the Express server: [paths]
Command that runs the full test suite: [command]
How to start the server, if it can be started: [command]
Branch to commit on: [branch]
May test files be edited, for example setups that import the Express app? [yes / no / only to point at the Fastify app]
Anything that must stay identical, such as routes or response formats: [fill in, or delete this line]
</context>

<original_prompt>
Migrate the server to Fastify.
</original_prompt>

<instructions>
Migrate the server in the 300-file TypeScript monorepo from Express to Fastify, and keep every test green. You will work autonomously for a few hours. Make the changes yourself rather than only suggesting them, and use tools to find missing details instead of guessing.

First context window:
- Run the full test suite and record the baseline result in tests.json before changing anything.
- Split the migration into units (for example a package or a group of routes). List each unit in tests.json with "passes": false. After that, edit tests.json only to change a unit's "passes" value.
- Create progress.txt for notes on what is done and what is next.

Every context window:
- Start: call pwd, review progress.txt, tests.json and the git log, then run the full test suite before starting new work. If the suite is not green, fix that first.
- Work on one unit at a time. Set a unit's "passes" to true only when the full suite is green with that unit migrated.
- End: commit with a descriptive message, update progress.txt, and leave the repo in a state that is ready to merge.

<standing_instruction>
A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.
</standing_instruction>
</instructions>

<verification>
Before reporting done, run the full test suite, the type-check and the build, and start the server if it can be started. Report which checks passed. If a check cannot run, say which one and why instead of reporting done.
</verification>

Migrate the server from Express to Fastify now, following the instructions above, and keep every test green.
```
Optional additions:
- [optional, from prompting-general.md > 5. Tool use and agentic tasks: the documented test-gaming prompt, "Please write a high-quality, general-purpose solution using the standard tools available..."] Keep or delete.
- [optional, from prompting-general.md > 5. Tool use and agentic tasks: prefer local, reversible actions and confirm before force-pushing, hard resets or deleting branches.] Keep or delete.
- [optional, from context-engineering.md > Long-horizon and multi-window tasks: if your harness compacts context, tell the model so it does not wrap up early, using the documented "Your context window will be automatically compacted..." text.] Keep or delete.
- If you control the system prompt, put the `<standing_instruction>` block at its end instead of in the prompt. [prompting-opus-5-5.md > Unattended agentic runs]
Facts checked: compiled 2026-10-10, not re-verified (no fetch tool in this session). Facts used: the Opus 5.5 ID and its `medium` start level, and Fable 5.1 as the runner-up.
Environment: advised only; the skill does not run the prompt or change the conversation's model or effort.
