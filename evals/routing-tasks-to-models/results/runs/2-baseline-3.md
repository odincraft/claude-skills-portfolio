# Eval 2 (multi-hour autonomous refactor), baseline, run 3

Skills invoked: none. Files written: none.

## Final message

## Recommendation

**Use Opus 5.5 at high effort.** A multi-hour, 300-file migration needs sustained coherence, careful handling of Express and Fastify semantic differences, and discipline about keeping tests green. Those matter more than speed. Higher effort levels mostly add cost and time on mechanical edits. If you want the strongest option and cost isn't a concern, use Fable 5.2 with the same setup. I'd avoid Sonnet 5.5 or Haiku 5.5 for the main run. They're fine for narrow mechanical subtasks, but not for a run this long.

**Set up a git repo first.** The directory I'm in isn't one, and an autonomous run needs commits for checkpoints and rollback.

## Improved prompt

```
Migrate this TypeScript monorepo's server from Express to Fastify (use the current stable Fastify major version). The goal is behavior parity: every existing test must pass at the end, and public API behavior must not change.

Before changing anything:
1. Run the full test suite, typecheck, and lint, and record the baseline results in MIGRATION.md. If any tests already fail, list them and don't count them against the migration.
2. Inventory all Express usage: routes, middleware, error handlers, body parsing, cookies/sessions, CORS, static files, file uploads, websockets, and any Express-typed helpers or test utilities (e.g. supertest). Write a migration plan to MIGRATION.md, ordered by dependency, with the riskiest areas flagged.

Execution:
- Work in small, package-by-package steps. After each step, run the typecheck and the tests for the affected packages, then commit with a clear message. Run the full suite after every few steps.
- Replace Express middleware with the Fastify equivalents (@fastify/* plugins, hooks, or plugins). Use @fastify/express or middie only as a temporary bridge, and remove it before finishing.
- Preserve behavior exactly: status codes, headers, error response shapes, route matching and trailing-slash handling, body and query parsing, and request/response lifecycle order. Where Fastify differs, note it in MIGRATION.md.
- Don't edit, skip, delete, or loosen existing tests to make them pass. If a test depends on Express internals (e.g. mocked req/res objects), adapt only the test harness, keep its assertions, and list each such change in MIGRATION.md.
- Don't change unrelated code, upgrade unrelated dependencies, or reformat files.

Done means:
- No remaining imports of `express` or Express types, and it's removed from every package.json and the lockfile.
- Full test suite, typecheck, and lint pass at the baseline or better.
- The server starts and a smoke test of the main endpoints works.
- MIGRATION.md has a summary: what changed, behavior differences, and open risks.

If you get stuck on something for more than a few attempts, record it in MIGRATION.md, move on to independent work, and report it at the end. Don't work around it by weakening tests.
```

## Why these changes

- **Baseline first:** "Keep tests green" is only measurable if you know what was green before.
- **Explicit prohibition on touching tests:** Otherwise a long autonomous run may "fix" failures by editing assertions.
- **Small committed steps:** They give you rollback points and keep the run from drifting.
- **Concrete definition of done:** It stops the run from ending early or leaving the Express bridge in place.
- **Stuck-handling rule:** It keeps one hard problem from burning hours of the run.

If you can share the repo's structure (e.g. how many packages and which Express middleware it uses), I can tighten the prompt further.
