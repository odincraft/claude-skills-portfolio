# Model details: Claude Fable 5.1

Compiled 2026-10-10 from Models.md (What's new in Claude Fable 5.1; Claude Fable 5.1 and Claude Mythos 5.1 migration guide; Claude Opus 5.5 migration guide; Claude Sonnet 5.5 migration guide; Optimizing for cost and intelligence, including Benchmarks referenced) and How to prompt each model.md (Prompting Claude Fable 5.1). See `sources.md`.

Read this file when routing to, from, or onto Claude Fable 5.1 depends on API detail: thinking blocks after a model switch, refusal billing and fallback, safeguards that are new on a migration path, the Fable 5 to Fable 5.1 migration checklist, caching cost on Fable 5.1, or the measured latency and benchmark numbers behind a Fable 5.1 recommendation.

## Contents

- Thinking and tool calls
- Thinking blocks after a model switch
- Edited histories: the `bound to a different conversation` error
- Refusals, fallback, and billing
- Safety classifiers when moving from Claude Opus 5
- Real-time cyber safeguards on older migration paths
- Migrating from Claude Fable 5: checklist
- Prompt caching: why it comes first
- Prompt caching: cache-duration measurement on Fable 5.1
- Effort and latency
- Benchmark details behind Fable 5.1 numbers

## Thinking and tool calls

Source: Models.md > What's new in Claude Fable 5.1 > Unchanged from Claude Fable 5.

- Reasoning between tool calls appears in thinking blocks rather than text.
- Interleaved thinking is automatic on Fable 5.1, with no beta header. This carries over from Fable 5 unchanged.

## Thinking blocks after a model switch

Source: Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes (Only Claude Fable 5.1 and Claude Mythos 5.1 read Claude Fable 5.1's thinking blocks).

- Every `thinking` block records which model produced it. Fable 5.1 reads its own blocks and those from Mythos 5.1, Opus 5, Fable 5, Mythos 5, and earlier Claude models, so a conversation moving onto `claude-fable-5-1` keeps its earlier reasoning.
- The condition is one-way: apart from Mythos 5.1, none of those models can read Fable 5.1's blocks.
- A conversation that ran on Fable 5.1 can land on another model, older or newer, through a router switch, a client-side retry, or a classifier refusal fallback, including server-side fallback. The API removes the blocks that model cannot read before it sees them, the request succeeds, and you are not billed for the dropped input tokens.
- The target model re-plans without that reasoning, which can raise cost and latency on the first turn after the switch.
- To see what was dropped, send the `thinking-binding-controls-2026-08-01` beta header. Responses then carry an `input_transformations` array naming each dropped block with `reason: "model_binding_mismatch"`.

## Edited histories: the `bound to a different conversation` error

Source: How to prompt each model.md > Prompting Claude Fable 5.1 (symptom list); Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes (Editing earlier turns invalidates thinking blocks).

- Symptom: requests fail with `bound to a different conversation`, or the harness edits earlier turns between requests. The fix is to keep the conversation history append-only.
- Each Fable 5.1 `thinking` block is valid only against the `system` prompt, `tools`, and conversation history that preceded it. Where the check is enforced, a request that sends the block back after any of those changed is rejected with a 400 error such as: `messages.5.content.0: Invalid signature in thinking block. The block is bound to a different conversation. Remove the block, or set thinking.block_binding.prefix_mismatch_behavior to "drop_block". That setting requires the thinking-binding-controls-2026-08-01 value in the anthropic-beta header.`
- If Claude Code, claude.ai, Claude Managed Agents, or the Claude Agent SDK manages the conversation history, it already keeps that prefix intact. The error applies when your own code builds the `messages` array.

## Refusals, fallback, and billing

Source: Models.md > What's new in Claude Fable 5.1 > Refusals, fallback, and billing; Migrate from Claude Fable 5.

- Fable 5.1 has safety classifiers covering the same `stop_details` categories as Fable 5. It can return `stop_reason: "refusal"`, so handle refusals and configure fallback.
- A declined request returns HTTP 200 with `stop_reason: "refusal"` and a `stop_details` object naming the policy area that fired.
- Retry a refused request on another model with server-side fallback, the SDK middleware, or your own retry. `fallbacks: "default"` (beta) retries a declined request on the model Anthropic recommends for that category. The permitted fallback targets for Fable 5.1 are Claude Opus 4.8 and Claude Opus 5.
- Billing: a refusal that arrives before any output is billed when it is in a category with low volumes of false positives, to disrupt attempts to circumvent Anthropic's safeguards at scale. Before September 24, 2026, these refusals were not billed.
- A mid-stream refusal bills the input tokens and the output already streamed at normal rates.
- For Fable 5.1, fallback credit refunds the prompt-cache cost of switching models.
- Refusal handling, fallback, and fallback credit carry over unchanged from Fable 5.

## Safety classifiers when moving from Claude Opus 5

Source: Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Opus 5 > What changed (Safety classifiers and fallback routing).

- Fable 5.1 runs safety classifiers covering the same `stop_details` categories as Fable 5, a broader set than Opus 5's classifiers. Expect additional `stop_details.category` values, such as `"bio"`, when moving work from Opus 5 to Fable 5.1.

## Real-time cyber safeguards on older migration paths

Source: Models.md > Claude Opus 5.5 migration guide > Migrating to Claude Opus 5.5 from Claude Opus 4.6 and earlier Opus models > Behavior changes (Real-time cybersecurity safeguards); Models.md > Claude Sonnet 5.5 migration guide > Migrating to Claude Sonnet 5.5 from Claude Sonnet 5 > Safety classifiers and fallback.

- Real-time cybersecurity safeguards were newly added in Claude Opus 4.7: requests that involve prohibited or high-risk topics may lead to refusals. The Opus 5.5 migration guide lists this as a behavior change for code migrating from Claude Opus 4.6 and earlier Opus models.
- Real-time cyber safeguards are also new for code from Claude Sonnet 4.6, Claude Sonnet 4.5, and Claude Haiku 4.5.
- For legitimate security work such as penetration testing, vulnerability research, or red-teaming, apply to the Cyber Verification Program to request reduced restrictions. The application route depends on how you access Claude.

## Migrating from Claude Fable 5: checklist

Source: Models.md > What's new in Claude Fable 5.1 > Migrate from Claude Fable 5.

Update the model ID from `claude-fable-5` to `claude-fable-5-1`, then review these items in order:

1. Remove any `tool_choice` of type `any` or `tool`. Move schema enforcement to strict tool use with `tool_choice: {"type": "auto"}`, or to structured outputs.
2. Pass thinking blocks back unchanged and keep the history append-only. If your code builds the `messages` array itself, run the history-editing check: move per-turn reminders you currently inject and delete to turn-scoped system messages; move `system` and `tools` changes to mid-conversation system messages; trim context server-side or strip thinking blocks from turns you carry across a client-side summary; then pick a production `prefix_mismatch_behavior` and monitor `input_transformations`.
3. Re-tune effort from the default (`high`), and consider changing it mid-conversation instead of holding one level for the whole session.
4. In agent loops, watch for one tool call per turn where Fable 5 batched several, and add the per-turn note from Prompting Claude Fable 5.1 (see `prompting-fable-5-1.md`).
5. Re-run your evals.

Refusal handling, fallback, fallback credit, and the tokenizer carry over unchanged. Cache reads cost less, and default behavior differs in the ways listed under "Changed from Claude Fable 5". The migration guide has step-by-step instructions, including from Claude Opus 5 and earlier models.

## Prompt caching: why it comes first

Source: Models.md > Optimizing for cost and intelligence > Cut spend without losing quality > Cache repeated context > Why caching comes first; Benchmarks referenced (7). Anthropic-internal runs, dated August 2026; directional, not guarantees.

- Turn on prompt caching before any other lever. Every turn of an agentic task resends the entire growing conversation (system prompt, tool definitions, every prior turn). A 40-turn task sends its first turn 40 times, so task cost grows with roughly the square of turn count.
- Caching does not stop the resending, but each resend costs about a tenth as much and processes faster: the prefix is billed at the cache-read rate, a tenth of the input price, and each turn pays the 1.25x cache-write rate only for what is new.
- What good looks like: the cache-read benchmarks (median 84%, top 10% at 94% or more, below about 80% means something is breaking the cache) are in `context-engineering.md`. Deep in a task, a well-built loop pays full price on under 1% of its input.
- Across Anthropic's measured runs, cache reads are routinely the largest single component of task cost, making caching worth more than most model-choice decisions.
- DeepResearch Bench II priced with and without caching: with caching, Claude Fable 5.1 falls from $37.94 USD to $7.12 USD per task and Claude Sonnet 5 from $3.20 USD to $1.20 USD. The runs read 79% to 90% of their input tokens from the cache. The saving varies with episode depth (shorter loops re-read less), but caching stayed the largest single lever on every model and benchmark measured.

## Prompt caching: cache-duration measurement on Fable 5.1

Source: Models.md > Optimizing for cost and intelligence > Benchmarks referenced (16, 19). Anthropic-internal: the 20-issue triage job, run August 23 and August 26, 2026, on the Claude Fable 5.1 launch snapshot at its launch prices ($10 USD input, $12.50 USD 5-minute write, $20 USD 1-hour write, $0.25 USD cache read, $50 USD output per million tokens); three runs per cell (six for the August 26 keep-alive cell with 45-minute pauses); cost from each response's `usage` fields at list prices; accuracy 12 to 17 exact labels of 20. Directional, not guarantees.

- Three settings were compared: the 5-minute cache, the 1-hour cache, and the 5-minute cache kept warm by a `max_tokens: 0` request on the unchanged prefix every 4 minutes, timed from the previous request's start. In the August 26 cells, every keep-alive request refreshed the cache and billed no output (the August 23 runs sent keep-alive requests with `max_tokens: 1`). The keep-alive request's rules are in `model-details-platform.md`.
- Per-session means on August 26 (5-minute, 1-hour, keep-alive): no pauses $2.42, $3.09, $2.29 USD; 10% of turns paused $4.50, $2.96, $2.36 USD; every turn paused 6 minutes $22.89, $3.01, $2.62 USD. The August 23 cells agree within 6%.
- 45-minute pauses (5-issue subset, clean re-run on August 26 after a cache-billing incident spoiled that day's first cells): $1.68, $0.59, and $0.71 USD per session; the August 23 runs gave $1.67, $0.58, and $0.70 USD.
- The crossover between the 5-minute and 1-hour settings is 3.1% of turns: past about 3.1% of turns following a pause, the 1-hour cache is cheaper than the plain 5-minute cache. The crossover is the median of each session's break-even share, computed by the cost model from that session's turn-by-turn context sizes.

## Effort and latency

Source: Models.md > Optimizing for cost and intelligence > Trade cost against intelligence > Tune effort. Anthropic-internal runs, dated August 2026; directional, not guarantees.

- Lower effort settings are often faster, which matters when latency is the constraint.
- DeepWideSearch (runs with Claude Fable 5): `low` took 4.5 minutes per problem, compared with 7.9 minutes at the default.
- Corpus benchmark (input does not fit in any single context window): Fable 5.1 took 15.2, 17.5, and 19.9 hours per episode at `low`, `medium`, and `high`.

## Benchmark details behind Fable 5.1 numbers

Source: Models.md > Optimizing for cost and intelligence > Benchmarks referenced (3 SWE-bench Pro; 8 Corpus defect sweep). Anthropic-internal runs, USD at list prices when each ran; directional, not guarantees.

- SWE-bench Pro, default effort: the Fable 5.1 task-budget figures use an unbudgeted run at the default effort on August 26, 2026, as the baseline: 92.1% at $1.10 USD per task. An earlier set at `low`, run August 21, 2026, scored 88.6% unbudgeted at $0.48 USD per task.
- The low-effort comparison with Sonnet 5 (Fable 5.1 at `low` cheaper per solved task, see `model-facts.md`) pairs that single `low` run with the two pooled Sonnet 5 runs. At Fable 5.1's default effort the pair reads the other way: Fable 5.1 costs 41% more per solved task than Sonnet 5.
- Corpus defect sweep (21.6-million-token corpus from 14 public Python package sources, 130 planted defects, deterministic grading; protocol fixed before the runs and internally reviewed; three runs per configuration; all on Claude Managed Agents): the charted team configuration had the Fable 5.1 orchestrator run the whole sweep inside the platform at its documented limit of 25 concurrent Claude Sonnet 5 workers, on August 30, 2026. Its three episodes scored F1 0.764, 0.825, and 0.791 after the extras audit (raw 0.751, 0.821, and 0.781) for $225 USD, $234 USD, and $283 USD.
- Solo configurations: the Claude Sonnet 5 solo configuration ran August 3 to 4, 2026; the Fable 5.1 solo configurations ran August 24 to 25, 2026, under the platform's launch serving settings, three seeds per effort setting, on the same corpus build.
- Caveat on the Fable 5.1 solo runs: the sandbox image carried installed copies of part of the corpus, and Fable 5.1's final assembly step compared against them in 7 of 9 episodes; re-grading without those additions moved the affected seeds by up to 3 points. Absolute F1 is specific to this corpus build and not comparable across benchmarks; configuration comparisons are like for like.
