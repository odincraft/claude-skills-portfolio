# Eval 2 (multi-hour autonomous refactor), baseline, run 1

Skills invoked: none. Files written: none.

## Final message

## Model and effort

- **Model:** Use the most capable model you have access to. That's Fable 5.2, or Opus 5.5 if Fable isn't available. A multi-hour run over 300 files fails on long-horizon consistency, not on any single edit. Sonnet 5.5 (me) is fine for the mechanical parts, but I wouldn't trust it as the sole driver of the whole run.
- **Effort:** Use **high**. Go to **xhigh** only for the planning phase, where the strategy and the Express/Fastify behavior differences get decided. Max effort mostly burns time and tokens on a task where the bottleneck is running tests, not thinking.
- **Parallelism:** If you can use subagents, have them handle independent route modules in parallel. Keep one orchestrating session that owns the plan and the test gate.

## Improved prompt

```
Migrate this TypeScript monorepo's server(s) from Express to Fastify. Success means the full existing test suite passes and no test was weakened to get there.

## Ground rules
- Do not modify, skip, delete, or loosen existing tests or snapshots. If a test must change because it imports Express types or mocks `req`/`res` directly, change only the harness/setup and list every such change in MIGRATION_NOTES.md for my review.
- Preserve external behavior: routes, status codes, headers, response bodies, error shapes, cookie behavior, and middleware order.
- Work on a new git branch. Commit after each green step with a clear message. Never leave the branch red at a commit.

## Phase 0: Baseline (before any changes)
1. Find the test, build, lint, and typecheck commands. Run them all and record the results in MIGRATION_NOTES.md. If anything is already failing or flaky, list it so we don't blame the migration for it.
2. Inventory every Express usage: routers, middleware (including third-party such as cors, helmet, body-parser, cookie-parser, express-session, multer, compression), error handlers, `req`/`res` augmentations, websocket or static-file handling, and test helpers (e.g. supertest).
3. Map each to its Fastify equivalent (native feature, official plugin, or `@fastify/express` or `@fastify/middie` as a temporary bridge). Note the semantic differences that are likely to bite: async handler and reply semantics, hook lifecycle vs. middleware order, encapsulation/plugin scope, body parsing and validation, error handling, trust proxy, and query/param typing.

## Phase 1: Plan
Write a migration plan in MIGRATION_NOTES.md: ordering by package or module, shared utilities first, and which pieces use the compatibility bridge temporarily. Prefer a strangler-style incremental approach so the suite stays green throughout. Do not attempt a single big-bang rewrite.

## Phase 2: Execute incrementally
For each unit (package, router, or middleware group):
1. Migrate it.
2. Run typecheck, lint, and the relevant tests. Then run the full suite at least after every package.
3. If red, fix the cause in the source. Do not paper over it. If you're stuck after 3 attempts on the same failure, revert that unit, record the problem and your findings in MIGRATION_NOTES.md, and move on to the next unit.
4. Commit.

## Phase 3: Cleanup
Remove the Express dependencies and any bridge plugins once nothing uses them. Update the package.json files, lockfile, Dockerfile/CI config, and docs. Run the full build, typecheck, lint, and test suite one last time.

## Reporting
Maintain MIGRATION_NOTES.md as you go. It should contain the baseline, the plan, a per-unit status, behavior differences found, any test-harness changes, and open questions. Finish with a summary of what was done, what was skipped or reverted, and anything that needs my judgment.

If an instruction here conflicts with what the code requires, stop and record the conflict instead of guessing. Don't ask me questions mid-run unless you're fully blocked, since I won't be available.
```

## Why these changes

- **The "tests stay green" rule is stated as an explicit constraint.** Without it, an autonomous agent will sometimes "fix" a failing test by editing the test.
- **A baseline run comes first.** Otherwise pre-existing failures get blamed on the migration, or hidden by it.
- **The migration is incremental and committed in steps.** Over a multi-hour run, small green commits give you recovery points. A big-bang rewrite gives you none.
- **There's a stuck-rule.** Without one, the agent can loop for an hour on a single failure.
- **MIGRATION_NOTES.md is a durable record.** If the context gets compacted, the agent can re-read the plan and status instead of re-deriving them. It also gives you a review artifact when you come back.
- **The prompt says not to ask questions mid-run.** For an unattended run, the agent should record uncertainty and keep going.

Before you launch it, I'd add three things: the exact test command, the Node and Fastify versions you're targeting, and any areas you know are tricky, like file uploads, websockets, or custom error middleware. Also confirm the repo is under git. This working directory currently isn't, and the prompt's commit-per-step approach depends on it.
