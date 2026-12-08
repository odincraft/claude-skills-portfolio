# Eval 2 (multi-hour autonomous refactor), baseline, run 2

Skills invoked: none. Files written: none.

## Final message

**Model:** Use the most capable model you have access to. That's Fable 5.2, or Opus 5.5 if Fable isn't available or is too costly. A multi-hour, 300-file migration punishes small mistakes that compound, like a misread plugin encapsulation rule or a quietly weakened test. Sonnet 5.5 (what I'm running on) is a reasonable cheaper choice, but I'd use it only if the work is split into small, well-specified chunks. I haven't compared the models' prices or benchmarks here, so check cost before you commit to a multi-hour run.

**Effort:** High. Max effort mostly adds cost and latency on routine file conversions. If the harness offers a step between high and max, use it only for the planning phase.

**Improved prompt:**

```
Migrate the TypeScript monorepo's HTTP server layer from Express to Fastify.
Work autonomously. Don't stop to ask questions unless you hit a real blocker.

Goal
- Every Express route, middleware, and error handler runs on Fastify.
- Externally observable behavior is unchanged: routes, status codes, headers,
  response bodies, error shapes, cookies, and body parsing.
- The Express dependency is removed when you finish.

Hard constraints
- The full test suite must be green at the end of every phase. Do not
  delete, skip, or loosen tests or assertions to get there. If a test
  needs to change because the framework API changed (for example supertest
  setup becoming app.inject), change only the harness and keep the assertions.
- No unrelated refactors, dependency upgrades, or formatting churn.
- Work on a branch and commit after each green phase so progress is revertable.

Process
1. Before editing, run the test suite and typecheck, and record the baseline
   (pass/fail counts and any pre-existing failures). Report pre-existing
   failures. Don't fix them.
2. Inventory all Express usage: apps, routers, middleware, custom error
   handlers, req/res augmentations, and third-party middleware such as cors,
   helmet, cookie-parser, and body-parser. Map each to its Fastify
   equivalent or plugin. Write the plan to MIGRATION_PLAN.md.
3. Migrate incrementally, one package or route group at a time. To avoid a
   big-bang cutover, add a thin compatibility layer where needed and remove
   it at the end.
4. Watch for behavior differences that tests may not catch: async error
   handling, middleware ordering versus hooks and encapsulation, body size
   limits, trailing-slash and case-sensitivity routing, query-string parsing,
   and the 404 and error response formats.
5. After each phase, run the tests, typecheck, and lint. Fix failures before
   moving on. If you're stuck on one failure after several attempts, log it in
   MIGRATION_NOTES.md and continue with independent work.

Done when
- The full suite, typecheck, and lint pass, and `express` appears nowhere in
  package.json files or imports.
- MIGRATION_NOTES.md lists behavior differences, workarounds, and anything
  deferred.
```

Before launching, I'd add three things:
- Your exact test, typecheck, and lint commands.
- Which package is the server entry point.
- Whether the migration must also keep the app deployable at each commit.

If you tell me those, I can tailor the prompt.
