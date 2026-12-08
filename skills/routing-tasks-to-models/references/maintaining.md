# Maintaining this skill

For maintainers; never read when answering. Testing, triggering, iterating, and distributing this skill, plus the change notes. The source rules behind these notes are in `skill-authoring.md`.

Contents:
- Testing, triggering, iterating, distributing
- Change notes

## Testing, triggering, iterating, distributing

- `evals/routing-tasks-to-models/evals.json` (in the portfolio repo, outside the skill folder): functional test prompts and expected behavior, spanning all four models, ambiguous tasks, and a no-execution case. Run them with and without the skill loaded (the no-skill run is the baseline: compare messages, failed calls, tokens) and 3-5 times per prompt for consistency, on every model the skill will run on (Haiku: is the guidance enough? Opus: is anything over-explained?). Rerun after any reference recompile and periodically for drift; bump `metadata.version` only when all pass. There is no built-in runner.
- Triggering: keep a set of 10-20 paraphrased should-trigger queries, should-not-trigger queries (general coding, unrelated topics), and ambiguous ones; aim for about 90% loading without explicit invocation, and test alongside other enabled skills. If it undertriggers, add keywords to the description; if it overtriggers, tighten the "Do not use" clause. To debug, ask Claude "When would you use the routing-tasks-to-models skill?" and compare its answer with the description.
- Iterating: revise with one Claude instance and test with a fresh one on real tasks. Watch which files it opens: a file it never reads may be unneeded or poorly signposted; one it reads every time may belong in this file. Low output quality calls for rewritten instructions or a new self-check item; persistent failures across updates call for retiring the skill.
- Distributing: custom Skills do not sync across surfaces, so upload this folder separately to claude.ai, the API, and Claude Code (`~/.claude/skills/` or `.claude/skills/`) from one Git source. Keep `SKILL.md` at the folder root, frontmatter within limits (name 64 characters, lowercase, hyphens; description 1024 characters), the upload under 30 MB, and this file under 500 lines. On the API each new version is a full snapshot: upload every file, keep `name` unchanged, and pin production to a version ID (`context-engineering.md` > Skill versions, monitoring, and distribution; `skill-authoring.md` > Organization-wide distribution).

## Change notes

0.6.31
- Row precedence for a kept Sonnet 5.5 (audit of 0.6.30, R1), following "One below start" (a kept Sonnet 5.5 or Fable 5.1 gets a test at `medium`) and "Keep, relabel" (the Sonnet 5.5 `low` credit keeps runner-ups at `low`): the task-type row's Sonnet 5.5 "simple high-volume" `low` sets only a Sonnet 5.5 runner-up's level, and for a kept model's test the rule 4 row wins (`decision-matrix.md` section 5). Eval 35's test is now `medium`.
- When a floor replaces the current model under the no-problem branch, the runner-up is the model the floor replaced at its section 5 level, not the user's current model, and the usual confidence levels apply (`decision-matrix.md` section 6; audit R2, W1, W4). New eval 39 (Haiku 5.5 user, Sonnet band, Opus 5.5 floor) separates the two readings; evals 37 and 38 name their runner-up's effort, and eval 38 its flip and confidence (W2, W3).

0.6.30
- Owner decision "One below start" (2026-10-19): the "Add the test" sweep on a kept model is one level below its start: `low` on Opus 5.5, `medium` on Sonnet 5.5 or Fable 5.1, whose start is `high` (`decision-matrix.md` section 5, rule 2/rule 4 row). Eval 37 covers a kept Sonnet 5.5.
- Owner decision "Fresh effort" (2026-10-19): when rule 1, 2, or 3 raises a happy user to a larger model, that model's effort comes from section 5, not the user's old level, since effort names are model-relative (`decision-matrix.md` section 4, rule 5). Eval 38 covers it (Sonnet 5.5 at `low` on computer use becomes Opus 5.5 at `medium`).

0.6.29
- Wording only, no routing change (audit of 0.6.28): the section 5 "rule 5 set the effort" row and the note above the worked examples now say that in rule 5's no-problem branch the effort is the user's current one and the later rows give only the level offered as a measured sweep or test (`decision-matrix.md` sections 5 and 7); eval 36 names its runner-up's model and effort, and Opus 5.5's start as a test only; the 0.6.26 note drops a stale "floor" phrase and the 0.6.28 note points to it correctly.
- Held for the owner: "Add the test" on Sonnet 5.5 and Fable 5.1, and the effort for a model a floor rule raises under rule 5's no-problem branch. Rule 5 is unchanged.

0.6.28
- Owner decision "Keep exactly" (2026-10-19): in rule 5's no-problem branch the user keeps their exact current effort (the default if none is stated), whether below, at, or above the default; any other section 5 level, lower or higher, is offered as a measured sweep or test, not applied (`decision-matrix.md` section 4, rule 5). This replaces the floor added in 0.6.26 (0.6.26 note below reworded to match). Eval 32 now keeps Sonnet 5.5 at `medium`; eval 36 (Opus 5.5 at `low`, kept at `low`) covers a user below the default.
- Owner decision "Add the test" (2026-10-19): when rule 4 chose Haiku 5.5 and rule 5 kept a larger current model, the kept model gets one level below its start, under the no-problem branch as a measured sweep (`decision-matrix.md` section 5, rule 2/rule 4 row). A happy Opus 5.5 user on an easy V2 job now gets `medium` with a sweep at `low`.

0.6.27
- Wording only, no routing change (audit of 0.6.26): eval 35 names its runner-up's effort (Haiku 5.5 at `low`); an agent, bot, or platform the user says runs on a model, or a prompt the user calls its system prompt, counts as API use (`example-answers.md`; `evals/evals.json`).
- Held for the owner: whether "Sweep first" keeps a happy user's current effort literally (would change eval 32), and whether the efficiency-first effort row extends to a larger model rule 5 keeps (`decision-matrix.md` section 5). Rule 5 is unchanged.

0.6.26
- Owner decision "Sweep first" (2026-10-19): in rule 5's no-problem branch the recommendation keeps the user's current effort (the default if none is stated); a lower section 5 level becomes a measured sweep on the user's own data, adopted only if quality holds (`decision-matrix.md` section 4, rule 5). Eval 35 covers it; eval 32 now keeps Sonnet 5.5 at `medium`; the review-themes example (no effort stated, so the default) is unchanged.
- Owner decision "Next model" at `max` (2026-10-19): a user already at `max` with a quality gap goes straight to the next model up at `low`, runner-up that model at `medium`, flipping if quality still falls short at `low`; this applies on every model, including Opus 5.5 once both `xhigh` and `max` were tried (Fable 5.1 at `low`, runner-up Fable 5.1 at `medium`) (`decision-matrix.md` section 4, rule 5).

0.6.25
- Wording only, no routing change (audit of 0.6.24): the documented verification pass that removes unsupported claims and marks them with [] changes what the user receives, so it goes under Optional additions unless the user asked the model to check or cite its claims; the "use only" and "I don't know" guards stay in the prompt (`example-answers.md`; `prompting-general.md` section 6).
- Held for the owner: rule 5's effort floor in the no-problem branch, and the case where the user is already at `max`. Rule 5 is unchanged.

0.6.24
- Owner decision "User's raise counts" (2026-10-19): a raise the user already made for this gap counts as rule 5's one raise, so a persisting gap on Haiku 5.5 or Sonnet 5.5 goes to the next model up at `low`, runner-up the current model one level above its current effort (`decision-matrix.md` section 4, rule 5). That runner-up flips if a side-by-side on the user's own data shows it matches the next model's quality at `low` (section 6). Eval 34 covers it.
- Owner decision "Content writing" (2026-10-19): a message or piece of content drafted from a source is content creation, not knowledge work, unless the deliverable itself is the analysis (`decision-matrix.md` section 5, knowledge-work rule). No example or eval changes.

0.6.23
- Wording only, no routing change (audit of 0.6.22): a product feature the user says they are building that generates output with a model counts as API use, even before a model is picked; the examples line in Optional additions states only what `prompting-general.md` section 2 says, and any advice the run adds is set off and not called documented (`example-answers.md`).
- Held for the owner: whether a raise the user made themselves counts as rule 5's one raise, with its runner-up flip and eval 34; and whether writing drafted from one source document is knowledge work. Rule 5 is unchanged.

0.6.22
- Owner decision "Next model" (2026-10-19): when a quality gap persists on Haiku 5.5 or Sonnet 5.5 after rule 5's one effort raise, the answer is the next model up at `low`, runner-up the current model one level higher, matching the Opus 5.5 clause (`decision-matrix.md` section 4, rule 5). The lease example and eval 33 already assumed this and are unchanged.
- Owner decision "Outcome flip" (2026-10-19): in rule 5's no-problem branch, a runner-up below the current model flips if a side-by-side on the user's own data shows it matches the current model's quality, replacing "if cost comes first"; "Adjusted pick" is unchanged (`decision-matrix.md` section 4; eval 32).
- The no-problem branch's "raised effort" is the level rule 5's quality branch would give from the recommended effort (the default if below it, otherwise one level up), as in the review-themes example (`decision-matrix.md` section 6; held from 0.6.21).

0.6.21
- Wording only, no routing change (audit of 0.6.20, class b): an effort a row names (Haiku 5.5's `high` for knowledge work) is not a step up needing a measured gain (`SKILL.md` Step 2 effort line and self-check; `decision-matrix.md` section 5); a reported error rate is a rule 5 quality gap, not a Q statement, and rework a reviewer absorbs is not a costly-error statement (`decision-matrix.md` section 2); a tool or app the user says calls a model counts as API use, and a rewrite rule scoped to one output type is offered for another only with its scope stated and no effort advice (`example-answers.md`); "short" per-request input means under 20k tokens (`prompting-general.md` section 2).
- Held: the no-problem flip's "raised effort" level (`decision-matrix.md` section 6), pending the owner's answer on where rule 5's quality ladder stops. Rule 5 is unchanged.

0.6.20
- Owner decision "Not chat" (2026-10-19): chat is a live exchange someone waits on; a draft a person edits before sending is not chat (`decision-matrix.md` section 5, task-type row). Eval 32 now expects Sonnet 5.5 at `high` with a Haiku 5.5 runner-up at `medium`.
- Owner decision "One level up" (2026-10-19): in rule 5's quality branch, effort is restored to the default if below it, or raised one level above the current effort if already at or above the default (`decision-matrix.md` section 4). New worked example (lease fields on Haiku 5.5 `medium` to `high`) and eval 33.
- Owner decision "2,000" (2026-10-19): V2 starts at 2,000 requests a day; fewer is V1 (`decision-matrix.md` section 2).
- Owner decision "Adjusted pick" (2026-10-19): in rule 5's no-problem branch the runner-up is the pick so far (section 3 plus rules 1-4), not the raw score; confidence is medium when that pick differs from the current model, and 'flips the model' means changing that pick (`decision-matrix.md` sections 4 and 6; worked example reworded).

0.6.19
- Wording only, no routing change (audit of 0.6.18, class b): eval 32 now scores 1 on Sonnet 5.5 (queue tagging), so its runner-up and confidence follow from the anchors; the no-problem branch's runner-up applies only when it gives a different model; 'flips the model' under rule 5 means moving the score into another band; field extraction is not knowledge work; a missing P or V is named under Confidence when a 2 would change the model or effort, and is the flip only when it leads to the runner-up (`decision-matrix.md` sections 5 and 6). The tests reminder is left out, or offered under Optional additions, when the task changes test code (`prompting-general.md` section 5).
- Held for the owner: the chat definition, rule 5 "effort restored" at or above the default, where V2 starts, and the no-problem runner-up source. Rule 5 is unchanged.

0.6.18
- Owner decision "Keep current" (2026-10-18): rule 5 gains a no-problem branch. A user who runs a current model and states no problem keeps it unless rule 1, 2, or 3 sets a floor above it, with its effort from section 5; the runner-up is the model the score gives (above: at `low`, flipping on a persisting quality gap; below: at its section 5 level, flipping if cost comes first), and confidence is medium when the score gives a different model (`decision-matrix.md` sections 4 and 6). A worked example (review themes kept on Haiku 5.5 at `medium`, runner-up Sonnet 5.5 at `low`) and eval 32 cover it; SKILL.md's effort-first line is unchanged. No existing example or eval contradicted it.

0.6.17
- Owner decision "Keep, relabel" (2026-10-18): Sonnet 5.5 keeps `low` for simple high-volume requests, so every Sonnet 5.5 `low` runner-up stands, but the credit is marked as this skill's own reading, not documented, and is cited to nothing; `routing-and-effort.md` section 5 names only chat, short tool tasks and latency for Sonnet 5.5 (`decision-matrix.md` section 5, task-type row).

0.6.16
- A missing P or V takes its 0 and counts as stated for the confidence levels; it is named under Confidence, and as the flip, only when P = 2 or V = 2 would change the model or the effort (`decision-matrix.md` section 6).
- A deliverable the user names makes T stated, not inferred (`decision-matrix.md` section 2; `example-answers.md`).
- The Runner-up line carries one flip condition, consistent with rule 5's effort for that runner-up (`decision-matrix.md` section 6).
- Example rules: an output the user already fixed is not a shorter-output lever; cost levers only when the user raised cost; Batch only when results up to 24 hours later are acceptable; Effort line keeps the row's two levels and asides out; Optional additions excludes client-side advice and its counts match the prompt (`example-answers.md`).
- Not changed: `decision-matrix.md` section 5's task-type row still credits "simple high-volume requests" to Sonnet 5.5. No reference states it for Sonnet 5.5, but removing it would change the Sonnet 5.5 `low` runner-ups in three examples and the tie-break worked example, so it waits for the owner.

0.6.15
- Owner decision "Confirm Sonnet": the Opus 5.5 wording "knowledge work with figures and sources" now reads as multi-step or agentic knowledge work (`decision-matrix.md` section 3 band table; `routing-and-effort.md` section 7); a new worked example shows a one-turn CFO memo with figures and costly errors on Sonnet 5.5 at `high`, runner-up Opus 5.5 at `medium` (`decision-matrix.md` section 7). No routing change.
- Owner decision "Apply on Haiku": Haiku 5.5 knowledge work now goes through the knowledge-work rows, from the `high` its row names: Q ≤ 1 (per "Costly wins") gives `medium`, Q = 2 or missing keeps `high` (`decision-matrix.md` section 5; `SKILL.md` knowledge-work bullet). No example or eval contradicted it.

0.6.14
- Template variables are placed once, in their input tags; `<original_prompt>` keeps the template verbatim and is followed by a bracketed line telling the user to escape that copy, so each input is inserted once and cached jobs keep the per-request variable out of the prefix (`prompting-general.md` section 2 and the section 8 order line; `example-answers.md`).
- A runner-up whose flip condition changes the task type takes the level for the new type (extraction on Haiku 5.5: its start, not the knowledge-work `high`) (`decision-matrix.md` section 6).
- Example rules: no paraphrase in quotation marks or called documented; model IDs in Facts checked only when the Model or Runner-up line states them; no outputs the user did not ask for; Haiku cache prices named as tier pairs (`model-facts.md` section 2 says so too); cost estimates say whether thinking tokens are included. One Optional additions line split in two. `example-answers.md` now has a Contents list (over 100 lines).

0.6.13
- Owner decision "Costly wins": "checkable" means a wrong result is caught before use, by a mechanical check or a person verifying every figure or clause; a human review counts toward Q ≤ 1 only when it verifies every figure or clause and the user did not state errors are costly; stated costly errors make Q = 2 even with a review (`decision-matrix.md` section 2 and the knowledge-work rule in section 5; `SKILL.md` knowledge-work bullet). Under it, an agent whose user states costly errors and a human review keeps the start level (for example Opus 5.5 at `medium`).

0.6.12
- Tie-break placement agreed across files: the Effort line carries the start level with its sweep or flip; Confidence names the two levels the row gives and that the start was kept (`decision-matrix.md` section 5; `example-answers.md`).
- The task-type effort row now cites real-time to `routing-and-effort.md` section 7, where it is, and Sonnet 5.5's "latency-sensitive work" to section 5 (`decision-matrix.md` section 5; no level changes).
- Strict instruction following includes rules that decide the output (eligibility rules, an approval policy, a scoring rubric) (`routing-and-effort.md` section 5 note).
- Example rules: a reading resolved from conflicting statements is inferred, and the conflict becomes the Runner-up flip; no unstated constraints in the master prompt; Effort line kept to one or two lines; the run's own advice is not presented as sourced (`example-answers.md`).

0.6.11
- `routing-and-effort.md` section 6's order line now matches step 4 and rule 5 (effort first, then the applicable section 8 levers, model change last); section 8 item 5 files removing retired or duplicated prompt text under the prompt audit, not input trimming; "strict instruction following" in the Haiku 5.5 row is defined (a policy fact sheet does not count).
- Example rules: Facts checked items are checked against the answer's other lines; inferred readings are marked inferred in Task read; Optional additions one line each; Opus 5.5's "explore broadly" sentence scoped to multi-source agents and carries the untrusted-content caveat; other effort levels named with the tie-break wording (`example-answers.md`).
- `SKILL.md`: size table refreshed (`routing-and-effort.md` 330 lines, 57 KB, `prompting-general.md` 161 lines, 50 KB); knowledge-work bullet and self-check name investigation agents ("Include agents").

0.6.10
- Owner decision "Include agents": the knowledge-work step-down covers tool-using agents doing analysis or investigation; no routing change (`decision-matrix.md` section 5, knowledge-work rule).
- Owner decision "Take lower": when the runner-up model's effort row names two levels for the task, the runner-up takes the lower one, matching the worked examples (`decision-matrix.md` section 6).
- Owner decision "Add it": rule 5's cost-lever list adds the prompt audit in its section 8 position, before shorter output, still only the levers that apply (`decision-matrix.md` rule 5; `routing-and-effort.md` section 6 step 4); sequence unchanged.

0.6.9
- Effort line holds level and reason, sweep, and applicable levers only; no formulas or daily totals, and no lever named only to rule it out (`example-answers.md`).
- Confidence self-check now defers to `decision-matrix.md` section 6 instead of restating it (`SKILL.md`).
- Haiku 5.5 tier threshold: prompt length counts all input tokens, cache reads and writes included (`model-facts.md` section 2; confirmed live 2026-10-17).
- Facts checked names the runner-up's ID only if the answer states it (`example-answers.md`).

0.6.8
- Self-check: the Facts checked line lists only facts the answer states (`SKILL.md`).
- Haiku 5.5 prices, cache reads included, are quoted with both tiers (`model-facts.md` section 2); a price the user asks about or the recommendation rests on goes in the Effort or Model line, not only in Facts checked; the masking example now shows this (`example-answers.md`).
- Cache prefix: with a long per-request document above the instructions, the cached prefix ends before it (`prompting-general.md` section 2).
- Owner decision "Add tie-break": when the model's row names two levels for one task, keep the start level, name both under Confidence, and make the other the sweep or flip (`decision-matrix.md` section 5; tie-break worked example in section 7).
- Owner decision "Tighten": V2 is thousands of requests a day or more; a few hundred a day is V1, and "a pipeline" alone no longer means V2 (`decision-matrix.md` section 2). No example or eval relied on it.
- Owner decision "Applicable only": name only the cost levers that apply, in section 8's order (`routing-and-effort.md` section 8 header; rule 5's parenthetical in `decision-matrix.md` and `routing-and-effort.md` section 6, sequence unchanged); section 7's knowledge-work line now places the effort step before the section 8 levers, as section 6 does; the email and unit-test examples drop levers that cannot apply.
- Eval 29 now expects the cache-friendly order for its nightly short-input job; evals 29 and 31 require both Haiku price tiers.

0.6.7
- Cached-job order fixed: a long per-request document (20k+) stays above the instructions even when caching is recommended (stable reference documents first, then the per-request document); only short per-request input moves last. Stable parts now include fixed reference content (category lists, guidelines, style guides, glossaries, standard terms) after the role (`prompting-general.md` sections 2 and 8; `example-answers.md`).
- Translation or rewriting to a named style guide or glossary is fixed-format and gets the examples slot (`prompting-general.md` section 2).
- Facts checked leaves out facts checked live but not stated in the answer (`example-answers.md`).
- Self-check wording: "Long per-request documents" (`SKILL.md`, word-neutral).

0.6.6
- Owner decision "Reorder": rule 5's lever parenthetical now follows `routing-and-effort.md` section 8's order (caching, input trimming, batch, shorter output) in `decision-matrix.md` rule 5 and `routing-and-effort.md` section 6 step 4; the keep-model, default-effort, sweep, levers, model-change sequence is unchanged.
- Owner decision "Exempt pipelines": input above the instructions covers long documents (20k+ tokens); in repeated or cached jobs with short per-request input, the stable parts come first and the input goes last, just above the closing request (`prompting-general.md` section 2 and the section 8 order line; `SKILL.md` Step 4 and Step 6 point there, word-neutral). Volume and caching examples now use that order (`example-answers.md`).

0.6.5
- Example rules: nothing off the template (no free-standing lever lists or extra sections), one-sentence reasons, API block only when the user says they call the API, platform caveats only when named, model named exactly as the cited section names it, "documented" only for verbatim wording, a `[question]` slot for recurring Q&A, Haiku prices with both tiers or none, and no effort row after rule 5. New JSON extraction pipeline example with its levers in the Effort line (`example-answers.md`).
- JSON extraction names Structured Outputs (`example-answers.md`; `prompting-haiku-5-5.md` > Classification and screening).
- Anchor clarifications, no band changes: never both inferred and missing; one-request weekly jobs are H0; release notes from several PRs are T1; "output is good" is not a stated Q (`decision-matrix.md` section 2); rule 5 effort ends the effort table (section 7 header).
- Examples slot placed after the instructions in the checklist order; no slot for recurring writing with no named format; third-party text defined, guard included when unsure (`prompting-general.md` sections 2, 6, 8).

0.6.4
- The masking and bill-too-high examples now use different surfaces from the evals (account numbers in chat logs; Sonnet 5.5 at `high` writing unit tests) and teach the same rules; held-out evals 29-31 use further wording (`example-answers.md`; `evals/evals.json`).
- The bill example lists the cost levers in `routing-and-effort.md` section 8's order, including the prompt audit; rule 5 wording unchanged.
- Example rules added: template fields only, one or two lines each; numbers only with the full caveat; API settings only for API builders; Facts checked names only facts used, Haiku prices with their tier. Every example now has a Facts checked line.
- The runner-up's effort is the level its model gets under the flip condition (`decision-matrix.md` section 6); the Haiku worked example and the ticket example now follow `routing-and-effort.md` section 4 on rerunning failures (`high`, only with a failure signal).
- `SKILL.md` required-reading row gives the new `example-answers.md` length.

0.6.3
- Rule 5's costs-too-high branch now has a runner-up (same model, one effort level below the recommendation), and the confidence rubric covers a model fixed by rule 5, inferred dimensions that flip nothing, and missing ones that flip nothing (`decision-matrix.md` section 6; rule 5 wording unchanged).
- "Inferred" means the request's words show the dimension: no Q from domain stakes; recurring "jobs" shows V1 (`decision-matrix.md` section 2; no band edges changed).
- Test-gaming, Scope, and investigate_before_answering wording goes only under Optional additions unless the user stated the rule (`prompting-general.md` sections 5 and 8).
- Rewrite checklist gains master-prompt order, citation accuracy, and the why "only as the user stated it" (`prompting-general.md` section 8); "fixed-format output" defined (section 2); the guard's "say so" clause may be adapted for output-only pipelines (section 6).
- Two new worked answers: redaction at volume (`low` on Haiku 5.5, tiered price stated) and bill too high on Opus 5.5 (the rule 5 sequence in one Effort line); Optional additions holds only rewrite suggestions and the examples line (`example-answers.md`).
- Evals 27 (citation accuracy) and 28 (third-party text without the untrusted-content guard fails).

0.6.2
- Step 6 now fails a master prompt that supplies third-party text without the untrusted-content guard; guard wording and scope are in `prompting-general.md` section 6.

0.6.1
- The fact audit no longer strips documented structure: instructions block, closing request, input above instructions, untrusted-content guard for third-party input, and a bracketed examples placeholder (never invented example data) always stay; a master prompt without an instructions block or closing request fails the audit (`SKILL.md` Step 4 and Step 6; evals 25 and 26).

0.6.0
- Missing Q no longer steps effort down: the knowledge-work step-down needs a Q ≤ 1 the user stated or clearly implied; a missing Q counts as 2 for effort only (`decision-matrix.md` sections 2 and 5).
- Master prompts add nothing the user did not state, including preferences, error-type priorities, style rules, deliverables, section lists, and length targets; rewrite-rule suggestions become bracketed options or Optional additions; new Step 6 fact audit (`SKILL.md` Step 4 and Step 6).
- Required reading by step, by section name, and a staleness check that always runs, with a Facts checked line (`SKILL.md` Workflow and Step 3).
- One order for "costs too high, quality fine" on a current model: keep the model, move to its default effort, recommend a measured sweep one level lower, then cost levers and a model change (`decision-matrix.md` rule 5; `routing-and-effort.md` section 6).
