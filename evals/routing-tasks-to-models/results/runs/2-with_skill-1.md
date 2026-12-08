# Eval 2 (multi-hour autonomous refactor), with_skill, run 1

Skills invoked: none. Files written: none.

## Final message

Task read: agentic coding (a framework migration); D2 H2 A3 Q0 T2 = C 9; P0 V0; text; no current model. A3, H2 and the multi-hour, tests-green framing are stated. D, T and Q are inferred. Not stated: how thorough the test coverage is, and whether the run spans several context windows.

Model: Claude Opus 5.5 (`claude-opus-5-5`). A score of 9 falls in the Opus band, which the docs describe as multihour autonomous coding and large refactors, and no override rule changes it. [model-facts.md > 1. Current lineup; decision-matrix.md > 3, 4]

Effort: `medium`, Opus 5.5's documented start. Sweep `high` on a slice of the repo only if your own runs show it gains something. [routing-and-effort.md > 5. Effort by model; prompting-opus-5-5.md > Effort guidance]

Runner-up: Claude Sonnet 5.5 at `medium`. It flips if you split the work into short, well-specified per-package tasks that a person checks (C = 6). Effort names are model-relative.

Confidence: high. The inferred dimensions are D, T and Q, and moving any one by a point leaves the model unchanged. Opus 5.5's effort row names two levels for this task: `low` for checkable work, and `high` or `xhigh` for long-horizon coding. I kept the start level, and each is a possible sweep.

Master prompt:
```text
I am moving a 300-file TypeScript monorepo's server from Express to Fastify, and every test has to stay green. This run is autonomous and will take a few hours, so no one will be answering questions along the way.

<original_prompt>
Migrate the server to Fastify.
</original_prompt>

<instructions>
Migrate the server to Fastify by making the changes directly in the repository, not by proposing them. Keep every test green. The server code lives at [where the server package(s) live in the monorepo]. The commands to run tests, type-check and build are [test, type-check and build commands].

The work is done when every part of the server that used Express runs on Fastify and every test passes.

Work in these steps:
1. Survey the server code and write a structured status file (JSON, for example migration_status.json). Use one entry per piece of the server to migrate (route, middleware, error handler, module), each with description, steps and passes fields, all starting as failing.
2. Work on one entry at a time, highest priority first. Edit the status file only by changing the passes field.
3. After each entry, run the tests, then commit with a descriptive message and append to a progress file (freeform text, for example progress.md).
4. Keep the repository in a state that could be merged after every commit.

At the start of any fresh context window: call pwd, review progress.md, migration_status.json and the git log, and run the test suite before starting new work, so you fix anything already broken first.
</instructions>

<unattended_run>
A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.
</unattended_run>

<verification>
Before reporting done, run a real check that exercises the change: the full test suite, the type-check and the build. Report the results from those runs. If a check cannot run, say which one and why instead of reporting done.
</verification>

Migrate the server to Fastify now, keeping every test green, and keep going until the whole migration is done and verified.
```

Optional additions (each is a documented suggestion, not your rule; keep or delete):
- [optional, from prompting-general.md > 5. Tool use and agentic tasks: "Please write a high-quality, general-purpose solution using the standard tools available. Do not create helper scripts or workarounds to accomplish the task more efficiently. Implement a solution that works correctly for all valid inputs, not just the test cases." This guards against making tests pass by special-casing them.]
- [optional, from prompting-general.md > 5: "Deliver what was asked, at the scope intended", with extras reported as follow-ups.]
- [optional, from prompting-general.md > 5: prefer local, reversible actions, and confirm before destructive or hard-to-reverse ones such as force-pushing. Unattended, a confirmation has no one to answer it, so decide where you want it.]
- I left out the documented "it is unacceptable to remove or edit tests" reminder. A Express-to-Fastify move will probably require editing test setup code, such as swapping supertest-style calls. [prompting-general.md > 5]

Facts checked: compiled 2026-10-10, not re-verified. No fetch tool for docs.claude.com was available here, and that compile is about two months old. This covers Opus 5.5's ID, its `medium` start, and the Opus-band reading.

Environment: advised only; the skill does not run the prompt or change the conversation's model or effort.
