# Eval 2 (multi-hour autonomous refactor), with_skill, run 3

Skills invoked: none. Files written: none.

## Final message

Task read: agentic coding migration. D2 inferred, H2 inferred, A3 stated (unattended for hours), Q0 inferred ("every test green" is a mechanical check), T2 inferred, so C = 9. P and V are missing and count as 0. Text only. No current model.

Model: Claude Opus 5.5 (`claude-opus-5-5`). C = 9 falls in the Opus band, and no override rule applies. [model-facts.md > 1. Current lineup; decision-matrix.md > 3, 4]

Effort: `medium`, the model's start. Opus 5.5 at `medium` matched or beat Opus 5 at `high` on coding evals. The sweep is `high`, tried only if your tests show regressions or the run stalls. [routing-and-effort.md > 5. Effort by model; prompting-opus-5-5.md > Effort guidance]

Runner-up: Sonnet 5.5 at `medium`. Flips if cost comes first.

Confidence: high. D, H, Q and T are inferred, but no one-point change flips the model. If H were 3, C = 10, which is still Opus. [decision-matrix.md > 6]

Master prompt:
```text
I'm migrating a TypeScript monorepo from Express to Fastify. This run is autonomous and will take a few hours, so no one is available to answer questions along the way.

<original_prompt>
Migrate the server to Fastify.
</original_prompt>

<instructions>
Migrate the server in this monorepo (about 300 files) from Express to Fastify, keeping every test green.

Setup:
- Server code location: [path(s) to the server package(s)]
- Fastify version to target: [version]
- Commands that run the tests, the type-check and the build: [commands]

Work incrementally, one package or module at a time, and act rather than only suggesting changes. Keep state outside your context window:
1. Before changing anything, run the full test suite and record the baseline in `migration-status.json`, with a pass/fail status per test file or package. Update only the status fields as work proceeds.
2. Keep a freeform `migration-progress.md` noting what is done, what is next, and anything blocking.
3. Commit with a descriptive message after each completed module.
4. If your context is cleared, start fresh: run `pwd`, read `migration-progress.md`, `migration-status.json` and the git log, and run the test suite before continuing.

Treat a turn with no tool call as a report, not as the end of the task. Continue until the migration is complete, or until a blocker prevents progress and you have recorded it in `migration-progress.md`.
</instructions>

<verification>
Before reporting done, run the full test suite, the type-check and the build, and report their actual results. If any of these cannot run, say which one and why instead of reporting done.
</verification>

Migrate the server to Fastify.
```

Optional additions:
- `[optional, from prompting-general.md > 5: the test-gaming wording, "Please write a high-quality, general-purpose solution using the standard tools available... Tests are there to verify correctness, not to define the solution."]` Check it suits a migration that edits tests.
- `[optional, from prompting-opus-5-5.md > Unattended agentic runs: the documented standing instruction about how turns end, added at the end of the system prompt from the first request]` It makes early text-only stops less frequent.
- `[optional, from prompting-general.md > 5: add "If you create any temporary files, scripts or helper files for iteration, clean them up at the end of the task."]`
- `[optional, from prompting-general.md > 5: the plan-validate-execute pattern, with the plan in a structured file, if you want a checked plan before the large edits.]`

Facts checked: compiled 2026-10-10, not re-verified. This session has no fetch tool, and the compile is about two months old. The Opus 5.5 ID and its `medium` default are as compiled.

Environment: advised only; the skill does not run the prompt or change the conversation's model or effort.
