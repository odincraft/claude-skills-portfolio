# Model details: platform and API

Compiled 2026-10-10 from Skill best practice.md (Agent Skills; Get started with Agent Skills in the API; Skills for enterprise; Using Agent Skills with the API), How to prompt each model.md (Prompting best practices; Prompting Claude Fable 5; Prompting Claude Opus 5.5), and Models.md (Choosing the right model; Optimizing for cost and intelligence; Claude Fable 5.1 overview). See `sources.md`.

Contents:
- Agent Skills on the API
- Adaptive thinking
- Changing effort mid-conversation
- Safeguard refusals and server-side fallback
- Prompt caching: keep-alive versus the 1-hour duration
  - The keep-alive (pre-warming) request
- Prompt caching: cost of a cache break by model
- Checking cache use and cost in `usage`
- Task budgets and output caps
- Deciding whether to upgrade or change models
- Reading the model comparison table
- Overview capability claim for current models
- Claude Fable 5.1 lifecycle status
- Measuring on your own workload
- Measured numbers: benchmark details (directional only)
- Measured numbers: elapsed-time runs on DRACO, HLE, and the physics set
- Forced tool use: what to send instead
- Thinking-block binding: recovery, testing, and the production setting
- Thinking blocks across models and accounts
- Migrating to Claude Fable 5.1 from Claude Opus 4.8 or earlier
- Computer use: moving an integration to the toolset
- Code from Claude 4.1 or earlier: stop reason and legacy headers

Read this file when the user is building on the Claude API and the answer depends on platform detail: running Agent Skills through the API, adaptive thinking, mid-conversation effort changes, refusals and fallback, prompt-cache duration and keep-alive, task budgets and output caps, deciding whether to change models, or the benchmark details behind a measured number.

## Agent Skills on the API

Source: Skill best practice.md > Agent Skills > Using Skills, Limitations and constraints; Get started with Agent Skills in the API > Step 2: Create a presentation, Create a Word document, Generate a PDF; Using Agent Skills with the API > Prerequisites, Container parameter, Long-running operations; Skills for enterprise > Organizing Skills at scale > Recall limits.

- Skills require the code execution tool. Enable it in the request and use a model from the code execution tool's model compatibility list.
- Any current code execution tool version satisfies the Skills requirement, including older versions such as `code_execution_20250825`. If you use a version other than the one in the examples, use the tool `type` listed on the code execution tool page. The quickstart's Step 3 code parses the result types that current tool versions return.
- Platforms: pre-built Agent Skills are available on claude.ai, the Claude API, Claude Platform on AWS, and Microsoft Foundry. On Microsoft Foundry, Agent Skills require a Hosted on Anthropic deployment. On Claude Platform on AWS and Microsoft Foundry, upload custom Skills through the Skills API.
- Claude Platform on AWS and Microsoft Foundry follow the same Skills limitations as the Claude API. In addition, Microsoft Foundry does not support the Skill version download endpoint (`GET /v1/skills/{skill_id}/versions/{version}/content`).
- Pass Skills in the `container` parameter of the Messages API: `container.skills` is a list of entries with a required `type` (`anthropic` or `custom`) and `skill_id`, and an optional `version` to pin a version (the examples use `"latest"`). The structure is the same for Anthropic and custom Skills.
- Include the code execution tool in `tools`. The quickstart examples use `claude-opus-5-5`, `max_tokens` 16000, an Anthropic Skill (`docx` or `pdf`, `version` `latest`), and `{"type": "code_execution_20260521", "name": "code_execution"}`. The Using Agent Skills with the API examples use `code_execution_20250825`.
- Recall limits: as a general guideline, limit the number of Skills loaded at once. Each Skill's name and description compete for attention in the system prompt, and with too many Skills active Claude may fail to select the right Skill or miss relevant ones. Measure recall accuracy with your evaluation suite as you add Skills, and stop adding when performance drops (Skill best practice.md > Recall limits).
- A request can include up to 20 Skills. If a role needs more Skills than one request supports, consolidate narrow Skills into broader ones or route requests to different Skill sets by task type.
- Start specific, consolidate later: start with narrow, workflow-specific Skills rather than broad, multipurpose ones, and consolidate related Skills into role-based bundles as patterns emerge. Merge narrow Skills into a broader one only when the consolidated Skill's evaluations confirm equivalent performance to the Skills it replaces (Skill best practice.md > Start specific, consolidate later).
- The Skills API is out of beta and needs no beta header. Migrating off `skills-2025-10-02` is optional: requests that still send it keep working and keep returning the beta response shapes. Removing the header switches those requests to the current documented shapes (Skill best practice.md > Migrate from `skills-2025-10-02`).
- A response can stop with `stop_reason: "pause_turn"`, which means the API paused a long-running Skill operation. Send the response back as-is in a subsequent request to let Claude continue its turn, or modify the content to interrupt and give additional guidance. The documented examples loop (up to 10 retries) while the stop reason is `pause_turn`, appending the response content as an assistant message and reusing the same `container.id`.

## Adaptive thinking

Source: How to prompt each model.md > Prompting best practices > Thinking and reasoning > Leverage thinking & interleaved thinking capabilities.

- Claude 4.6 and later models and Claude Mythos Preview use adaptive thinking (`thinking: {type: "adaptive"}`), where Claude decides when and how much to think. On Claude Fable 5.1, Claude Mythos 5.1, Claude Fable 5, Claude Mythos 5, and Claude Opus 5.5, thinking is always on and adaptive thinking is the only mode.
- Thinking depth depends on two factors: the `effort` parameter and query complexity. Higher effort elicits more thinking, and so do more complex queries. On easier queries that do not need thinking, the model responds directly.
- In internal evaluations, adaptive thinking reliably drove better performance than extended thinking. Move to adaptive thinking.
- Use adaptive thinking for workloads that need agentic behavior: multistep tool use, complex coding tasks, and long-horizon agent loops. Older models use manual extended thinking with `budget_tokens`.

## Changing effort mid-conversation

Source: How to prompt each model.md > Prompting Claude Opus 5.5 > Calibrate effort; Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Fable 5 > Recommended changes (Change effort mid-conversation (beta)).

- Changing the top-level `effort` value between requests invalidates the prompt cache. To change the level partway through a conversation, use a per-message effort change (beta), which keeps the cache.
- A per-message effort change holds for every later turn until another change replaces it.
- On Claude Fable 5.1, a `role: "system"` message carrying only `output_config` (for example `{"role": "system", "content": [], "output_config": {"effort": "low"}}`) raises effort for a hard step or lowers it for routine ones without invalidating the prompt cache. It requires the `mid-conversation-output-config-2026-07-01` beta header.
- Placed between an `assistant` turn and the next `user` turn, the effort-only message takes effect from that `user` turn. Placed directly after a `user` turn with new input, it sets the level for Claude's reply to that turn.
- A `user` turn that holds only tool results does not count as new input: the change waits for the next `user` turn with new input.
- The level then holds until another `role: "system"` message changes it. Only the named levels are accepted: `low`, `medium`, `high`, `xhigh`, `max`.

## Safeguard refusals and server-side fallback

Source: How to prompt each model.md > Prompting Claude Opus 5.5 > Safeguard refusals; Prompting Claude Fable 5 > Recommended scaffolding changes.

- Claude Opus 5.5 runs safety classifiers, including for biology, cybersecurity, and reasoning extraction.
- Biology: the Opus 5.5 biology safeguards are the same as Claude Fable 5.1's and are new if you are coming from Claude Opus 5. Everyday health and educational questions are unaffected. If the biology classifier gets in the way of an organization's life sciences work, apply to the Life Sciences Verification Program.
- Cybersecurity: finding vulnerabilities in source code is allowed; high-risk dual-use cybersecurity activities are not. If the classifier gets in the way of an organization's legitimate security work, apply to the Cyber Verification Program.
- Reasoning extraction: requests that push the model to reproduce its internal reasoning in the response text may be declined with the `reasoning_extraction` category (the Opus 5.5 and Fable 5 pages both say so). Remove such instructions, set `display: "summarized"`, and read the summarized reasoning from the thinking blocks. You can still ask for a short explanation of the answer or a summary of the actions taken.
- A classifier decline arrives as a normal response with `stop_reason: "refusal"` and a `stop_details` object naming the category. Server-side fallback (`fallbacks: "default"`) can retry declined requests on a fallback model, except `reasoning_extraction` declines: server-side fallback does not retry those and returns the refusal to you.
- When migrating, audit existing skills, system prompts, and harness instructions for reflection or show-your-thinking instructions (anything that tells the model to echo, transcribe, or explain its internal reasoning as response text).
- If the application needs reasoning visibility, read the structured `thinking` blocks from adaptive thinking instead, and use a send-to-user tool to surface progress during long runs.

## Prompt caching: keep-alive versus the 1-hour duration

Source: Models.md > Optimizing for cost and intelligence > Cache repeated context > Pick the cache duration; Benchmarks referenced (16, 19). Anthropic-internal measurements on a triage job (Sonnet 5 and Opus 5 on August 23, 2026; Opus 5.5 on September 19 and 20, 2026), three runs per cell, cost from `usage` at list prices; directional, not guarantees.

- The 1-hour duration costs 2x the input price to write instead of 1.25x for the 5-minute duration. A keep-alive request instead keeps the 5-minute cache warm by re-reading the prefix at the cache-read price, so which is cheaper depends on each model's cache-read multiplier.
- Crossover by model: on Claude Sonnet 5 and Claude Opus 5.5, the 1-hour cache became the cheaper setting once about 1 turn in 30 followed a pause. Every current model uses the same cache-write multipliers, and every model except Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5.5, and Claude Sonnet 5.5 the same cache-read price; Claude Sonnet 5.5 has the same multipliers as Claude Opus 5.5. So the crossover is in the same range on the other models; Fable 5.1 is the exception covered below.
- Claude Sonnet 5 and Claude Opus 5: keep-alive requests cost about 8% less than the 1-hour duration on Sonnet 5 when 1 turn in 20 followed a pause, but about the same at 2 in 20; on Opus 5 they saved nothing measurable. With a pause of 6 minutes or more before every turn they cost more on both. Use the 1-hour duration instead of keep-alive on Sonnet 5 and Opus 5.
- Claude Fable 5.1: cache reads cost 0.025x the input price ($0.25 USD per million tokens) while cache writes keep the standard multipliers, so keep-alive is cheap and the 1-hour write premium is the larger bill. Keeping the 5-minute cache warm cost 13% to 20% less per session than the 1-hour cache whenever pauses ran for minutes; only with pauses near 45 minutes did the 1-hour cache win, by about $0.12 USD a session. On Fable 5.1, keep the 5-minute cache warm while a person is away for minutes, and buy the 1-hour duration when pauses run toward an hour.
- Claude Opus 5.5: cache reads cost 0.05x the input price. Keep-alive requests cost 8% to 13% less than the 1-hour duration when 5% or 10% of turns followed a pause of 6 to 32 minutes (at the default `medium`; 10% to 18% less at `high`), but more with a pause before every turn: about 4% to 6% more at 6-minute pauses (9% to 10% at 20 minutes), rising to over 50% more at 45-minute pauses (56% to 58%). On Opus 5.5, keep the 5-minute cache warm when only a turn or two in 20 follow a pause of up to about half an hour; otherwise use the general duration rules.
- These keep-alive measurements sent `max_tokens: 1`. For the `max_tokens: 0` request below, Anthropic's pre-launch API tests on Opus 5.5 show that it writes the cache and that the next request reads it; whether it refreshes an existing entry was not measured on Opus 5.5.

### The keep-alive (pre-warming) request

- Send the previous request again with `max_tokens` set to 0 within 4 minutes of the previous request's start, and every 4 minutes after that. Drop `stream` if it was set (a `max_tokens: 0` request cannot stream).
- Count from the request's start, not its response's end: the cache's 5-minute lifetime runs from the start of the request that wrote or refreshed the entry, so time spent generating counts against it.
- The request refreshes the cache's lifetime, generates nothing, and bills only the cache read. Do not change a byte of the prefix. Do not use `max_tokens: 1`, which samples a token for no reason.
- Re-send the request's headers as well as its body. If requests carry an `anthropic-beta` header (for a task budget, for example), the keep-alive request needs the same header, or the beta-gated fields in the replayed body are rejected.
- A `max_tokens: 0` request is rejected when the request sets `thinking.type: "enabled"` (the default adaptive thinking on Claude Fable 5.1 is fine), structured outputs, or a forced tool choice. On those workloads, buy the 1-hour duration instead.
- A `max_tokens: 0` request is also rejected when it carries the top-level `compaction` parameter, so do not re-send a compaction request from compaction on demand as a keep-alive request.

## Prompt caching: cost of a cache break by model

Source: Models.md > Optimizing for cost and intelligence > Cache repeated context > What breaks the cache.

- The stakes are highest on Claude Fable 5.1 and Claude Mythos 5.1, where a break re-writes the prefix at 1.25x the input price instead of reading it at 0.025x.
- On a 100,000-token prefix, one broken turn costs: $1.25 USD instead of $0.03 USD on Fable 5.1 and Mythos 5.1 (50 times the read); $0.50 USD instead of $0.02 USD on Claude Opus 5.5 and $0.25 USD instead of $0.01 USD on Claude Sonnet 5.5 (25 times); 12.5 times the read on the other current models.

## Checking cache use and cost in `usage`

Source: Models.md > Optimizing for cost and intelligence > Measure on your own workload.

- In agent loops most input tokens should be cache reads. If `cache_read_input_tokens` is small next to `input_tokens` plus `cache_creation_input_tokens`, check that caching is engaged and that the prefix stays the same between requests.
- When the advisor tool or compaction is enabled, some tokens are reported only in `usage.iterations` and not in the top-level totals. Sum over `usage.iterations` instead, and price `advisor_message` entries at the advisor model's rates.

## Task budgets and output caps

Source: Models.md > Optimizing for cost and intelligence > Set budgets and output caps; Benchmarks referenced (12).

- Task budgets are in beta (beta header `task-budgets-2026-03-13`) on the most recent models; check the task-budgets support table for which.
- Start the budget near your loop's 90th-percentile token usage, then tighten.
- Budgets below the current 20,000-token floor are rejected, and very tight budgets can produce refusal-like behavior.
- Set the budget once, on the first request: a mid-task change invalidates the cache.
- The budget is advisory: it steers the model rather than stopping it, so verify adherence on your workload.
- Per-turn output on an internal repository-task benchmark at a 128,000 cap (Anthropic-internal, Opus 5.5 run September 19, 2026, Fable 5.1 run August 20, 2026): almost every turn finished far below either cap, with medians of a few hundred tokens. No Opus 5.5 turn reached the cap (the longest was about 61,000 tokens, and 0.56% of its turns exceeded 16,384); one Fable 5.1 turn reached 128,000 (0.46% of its turns exceeded 16,384). The rare long turn is what the higher cap buys.

## Deciding whether to upgrade or change models

Source: Models.md > Choosing the right model > Decide whether to upgrade or change models.

1. Create benchmark tests specific to your use case. Having a good evaluation set is the most important step in the process.
2. Test with your actual prompts and data.
3. Compare performance across models for accuracy of responses, response quality, and handling of edge cases.
4. Weigh performance and cost tradeoffs.

## Reading the model comparison table

Source: Models.md > Models overview > Compare models (table notes); Claude Fable 5.1, Claude Opus 5.5, Claude Sonnet 5.5, and Claude Haiku 5.5 overviews > How it compares (table notes).

- Comparative latency (Slower, Moderate, Fast, Fastest) is relative to the current lineup, as published in the models overview. Actual latency depends on prompt length, output length, and thinking effort.
- Default effort is the effort parameter's default on the Claude API. Set effort explicitly to use a different level. Models without a value in that column don't support the effort parameter.
- Knowledge cutoff is the reliable knowledge cutoff: the date through which the model's knowledge is most extensive and reliable.

## Overview capability claim for current models

Source: Models.md > Models overview > Prompt and output performance.

- The models overview states that current Claude models deliver top-tier results in reasoning, coding, multilingual tasks, long-context handling, honesty, and image processing. Per-model gains are in `model-facts.md`. For general and model-specific prompting guidance, the page points to Prompting best practices. The page's notes on response length and on migrating from an earlier generation are in `prompting-general.md`.

## Claude Fable 5.1 lifecycle status

Source: Models.md > Claude Fable 5.1 > Specifications > Capabilities.

- Claude Fable 5.1 status: Active (latest). Released September 1, 2026.

## Measuring on your own workload

Source: Models.md > Optimizing for cost and intelligence > Measure on your own workload.

The page's numbers reflect list prices at the time of measurement and will drift as models and prices change; your escalation rate, how cleanly tasks split, and transcript length move them too. The method stays the same:

1. Pull a few tasks from production logs, weighted like real traffic, and write outcome checks for each (tests pass, ticket closed, row count correct). Record cost per task beside the score: price the five priced token counts in each response's `usage` at their own rates (uncached input, 5-minute and 1-hour cache writes at 1.25x and 2x the input price, cache reads, and output), summed across the task's requests (the Usage and Cost API reports the aggregate). On a model priced by prompt length, such as Claude Haiku 5.5, a request whose prompt (cache reads and writes included) is over the threshold pays the higher prices for all of its tokens.
2. Baseline the model tiers across effort levels, not only the default, and plot score against spend. A multi-model configuration must beat the single model's whole curve.
3. If the curve shows a gap effort cannot close, add the multi-model strategy that fits and re-run the suite.
4. Run the winner in shadow on a traffic slice before cutover, then keep the suite running.

## Measured numbers: benchmark details (directional only)

Source: Models.md > Optimizing for cost and intelligence > Trade cost against intelligence > Compare models on cost per task; Combine models > Advisor strategy, Orchestrator strategy; Benchmarks referenced (1, 2, 4, 6, 9, 10, 11, 13, 15, 20). Anthropic-internal runs, USD at list prices when each ran, dated August to October 2026; directional, not guarantees.

- Internal agentic-coding benchmark (370 repository tasks graded by the repositories' own tests): Claude Opus 5.5 at its default (`medium`) scored 86.6% against 84.2% for Claude Fable 5.1 at `medium` (a single Fable 5.1 run), for under a third of the cost per attempt ($0.84 USD against $2.68 USD).
- Same benchmark, advisor pairing: an Opus 5.5 executor at `high` with the released Fable 5.1 as advisor ran five attempts per task (1,845 attempts scored). It is compared with Fable 5.1 alone at `high`, its default, one attempt per task on October 7, 2026: 85.7%, 317 of 370 tasks. The 279 attempts in which the advisor was turned away under load were re-run. The August pairing averaged about two advisor consultations per attempt; the Opus 5.5 pairing requested 1.39 and received 1.35. Costs are per attempt. An earlier measurement through Claude Code's advisor mode also ranked its advisor pairing above both of its models alone.
- DeepSWE: 113 original tasks across five languages with program-based verifiers; pairings ran two runs each on August 7, 2026, using a client-side advisor loop rather than the advisor tool, with identical accounting. Single-model effort sweeps are single runs priced from token counts, a cache-aware approximation. Costs per task are run totals divided by 113.
- GPQA Diamond (198 questions): Claude Sonnet 5.5 alone tied Opus 5.5 alone at 91% with refusals counted as wrong, but only because Opus 5.5 refused six biology questions per run against Sonnet 5.5's one. On the questions each answered, Opus 5.5 led by about 2 points (Opus 5.5 scored 93.5% on the questions it answered). Claude Haiku 5.5 alone scored 6 points below Opus 5.5 (85%).
- Chartography (100 questions; run-to-run spreads up to 10 points): Opus 5.5 at `low` scored 70, 68, and 68 alone, and 59, 63, and 63 with a Fable 5.1 advisor configured, in which it consulted the advisor on 1 of 300 tasks. A Claude Opus 5 executor at `low` with a Fable 5.1 advisor scored 63.0 and 67.0 (mean 65.0) at $0.47 USD a chart, consulting the advisor on 88% of tasks in each run. Costs assume the agent's shared system prompt and tools are already cached; a chart run on its own costs about $0.03 USD more with Opus 5 or Opus 5.5 and about $0.12 USD more with Fable 5.1.
- BrowseComp effort figures use a 500-problem cut, one to three runs per setting, run August 3, 2026, with the default point pooling two runs from July 26 to 27, 2026.
- BrowseComp cost insurance (a routine slice of 10 reliably solved problems from a 26-problem slice; 50 delegated runs, August 1 to 2, 2026; 70 solo runs, 50 from August 2 to 3, 2026 and 20 archived from July 12 to 13 and August 1, 2026): a Claude Fable 5 orchestrator with one Claude Sonnet 5 worker cost about half as much as Fable 5 alone on average, $6.45 USD compared with $11.99 USD per run in expectation. Delegated figures carry a measurement band of about 20%.
- WideSearch (broad web-research tasks graded on a many-row table's completeness and accuracy): 200 problems, 3 runs per configuration, run August 1 to 2, 2026. The cost-concentration chart is a separate 20-problem run, 3 runs per problem, run August 3 to 4, 2026, costed from per-request billing records.
- GDPval (knowledge-work deliverables graded against task rubrics): a 210-task run of the released gold set, one attempt per task, run August 2, 2026. A Claude model grades, so absolute scores may differ from published results.
- DeepWideSearch: 220 questions across 15 domains, each combining many-row collection with multi-hop retrieval; measured on the benchmark's standing row set, 3 runs per configuration, run August 2, 2026 (the single-worker team point ran July 26 to 27, 2026).
- Terminal-Bench 3 (74 tasks on Claude Managed Agents; the rest of the setup is in `model-details-legacy.md`): each task gets three times the memory it specifies, from 6 GiB to 96 GiB, with extra memory for the 12 tasks that run helper services. The agent had no general internet access: its containers could reach an internal package mirror, a short list of download sites including GitHub and the Python Package Index, and a few sites specific to some tasks, and eight of the tasks had no network access at all.
- Data-file question set (25 aggregate questions over a 1,862-row CSV slice, run August 19, 2026): the file arm uploads the CSV through the Files API and uses the `code_execution_20260120` tool. The runs used Sonnet 5 and Opus 5 with thinking disabled, because the in-context arm cannot complete at the default.

## Measured numbers: elapsed-time runs on DRACO, HLE, and the physics set

Source: Models.md > Optimizing for cost and intelligence > Show the model elapsed time; Benchmarks referenced (21. DRACO; 22. HLE; 23. Physics set). Anthropic-internal runs on Claude Opus 5.5, September 24, 2026; directional, not guarantees. The other setup details are in `model-details-opus-5-5.md` > DRACO elapsed-time measurement and `model-details-legacy.md` > How measured numbers involving legacy models were produced.

- DRACO: all configurations of a set started together. Time is the wall-clock time of an attempt, from its first request to the end of the last request by any agent, including tool runs, averaged over a task's attempts.
- DRACO cost: each task's requests are priced at Opus 5.5's public list prices, with prompt caching billed as for a customer who sets a cache breakpoint at the end of each request and uses the 5-minute cache lifetime. Each request reads the previous request's prompt from the cache and writes the rest. An attempt's first request, and any request that starts more than 5 minutes after the one before it, writes its whole prompt. Costs cover model tokens only; the harness's tools add no charges.
- DRACO intervals are 95% bootstrap intervals over tasks, and score changes are paired differences over tasks.
- HLE uses the same setup as DRACO. Claude Opus 5 compares each answer with the reference answer using the benchmark's published judge prompt. Scores cover 493 questions in every configuration: for five of the others the grading request was over the judge's 1M-token limit, and two are left out because the run of the single agent without the changes stopped before three of its attempts on them finished. Time and cost ratios cover 492 questions for the single agent and 491 for the team, because one or two questions have no timing.
- HLE averages: average time fell further than the typical question's. Average time fell 43% and average cost 37% (against 14% and 9% on the typical question), because the changes cut a few very long questions short.
- Physics set: the score is the mean grade over a problem's attempts, averaged over problems, in points out of 100. Claude Opus 4.6 grades with the set's grading prompt. Otherwise the setup is that of DRACO.

## Forced tool use: what to send instead

Source: Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes, Recommended changes (Change instructions and tools with mid-conversation system messages), Migration checklist; Migrating to Claude Fable 5.1 from Claude Opus 5 > Migration checklist; Migrating to Claude Fable 5.1 from Claude Opus 4.8 or earlier > Migration checklist; Migrating to Claude Mythos 5.1 from Claude Mythos 5 > Migration checklist.

- Forced `tool_choice` (`{type: "any"}` or `{type: "tool", ...}`) returns a 400 error on Claude Fable 5.1 and Claude Mythos 5.1. Replace it with `{type: "auto"}` plus an explicit instruction and `strict: true` tools, or with JSON outputs.
- Put the instruction in the `user` turn, or in a mid-conversation `role: "system"` message when your application requires the call. The guide's example appends, after the latest user turn, a system message stating that the application requires a call to the named tool on the current turn, to begin the response with that call, and not to reply with text only. Appending it leaves the earlier turns unchanged.
- Keep the `role: "system"` message in the history on later requests, as with any other turn. Mid-conversation system messages need no beta header. `tool_choice: {"type": "none"}` still works for a turn that must not call tools.

## Thinking-block binding: recovery, testing, and the production setting

Source: Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes (Editing earlier turns invalidates thinking blocks), Migration checklist.

- The 400 error for a thinking block bound to a different conversation is permanent for that request body: an automatic retry loop won't clear it.
- To continue without the invalidated reasoning instead of failing, either strip the `thinking` blocks from the history and retry once, or send the `thinking-binding-controls-2026-08-01` beta header and set `thinking.block_binding.prefix_mismatch_behavior` to `"drop_block"` (the default is `"error"`).
- With `"drop_block"`, the API drops the mismatched block and every thinking block after it in the conversation, and reports each with `reason: "prefix_binding_mismatch"` in the response's `input_transformations` array.
- The token counting endpoint runs the same check.
- On accounts created before August 31, 2026, the API records the mismatch but doesn't act on it unless the request sets `prefix_mismatch_behavior`, which opts into enforcement. On those accounts, with the beta header sent and the field unset, the response lists each block that failed the check in `input_transformations` as a `thinking_mismatch_allowed` entry.
- New accounts are enforced by default even if yours isn't. If you ship a tool or framework that people run with their own API key, test with the field set before launch: your key is probably on an older account, and your users on new ones hit the check before you do. To see whether your own account is enforced by default, send a request that edits history without the beta header: a 400 that names the header means it is.

To check an existing integration:

1. Capture the exact request bodies it sends over a few normal turns, including a compaction or a tool change if your product has them. For each pair of consecutive requests, compare the `system` prompt, the `tools` array, and the shared prefix of `messages`: they should be byte-identical up to the newly appended turns. An expected exception is a request that swaps in a signed `compaction` block from on-demand compaction: the block replaces the messages it summarizes at the front of `messages`, and everything after it should still match.
2. Run a normal multi-turn session against `claude-fable-5-1` with the `thinking-binding-controls-2026-08-01` beta header and `prefix_mismatch_behavior: "drop_block"`, and log `input_transformations` on every response. An empty array on every turn means the history is intact. An entry with `reason: "prefix_binding_mismatch"` means something before the block at `path` changed since the previous request; fix every one. An entry with `reason: "model_binding_mismatch"` means the conversation switched models, which is expected after a model switch and isn't a bug in your code. This works from any account, because setting the field opts the request into enforcement. In CI, set `"error"` instead so an edit fails the run.
3. Choose a production setting. Leave the default `"error"` if a prefix mismatch can only mean a bug in your code, or set `"drop_block"` to drop the affected blocks instead of failing. Monitor the 400s or the `input_transformations` entries either way.

Dropping thinking blocks once, at a compaction boundary for example, has little effect. An integration that invalidates prior thinking on every request restarts the prompt cache each time, which can raise cost per task.

## Thinking blocks across models and accounts

Source: Models.md > What's new in Claude Opus 5.5 > Breaking changes > Thinking blocks are tied to the model and the conversation; Claude Haiku 5.5 (overview); What's new in Claude Haiku 5.5 > Replaying thinking blocks across accounts; Claude Haiku 5.5 migration guide > Replay thinking blocks through the account that produced them.

- On the Claude API, Claude Fable 5.1 and Claude Mythos 5.1 read thinking blocks from Claude Opus 5.5; no other model does. A conversation that moves from Claude Opus 5 onto Opus 5.5, or from Opus 5.5 up to Fable 5.1 or Mythos 5.1 on the Claude API, keeps its reasoning.
- A conversation that moves from Opus 5.5 to any model other than those two, or onto Opus 5.5 from a Claude Fable or Claude Mythos model, runs the turns after the switch without the previous model's reasoning.
- When a request carries a block the target model can't read, the API drops it before the model sees it: the request succeeds, and dropped blocks aren't billed. With the `thinking-binding-controls-2026-08-01` beta header, the drop is reported in a top-level `input_transformations` array.
- Thinking blocks from Claude Haiku 5.5 work only in the account that produced them, or in an account linked to it. When another account sends one of these blocks, the API drops the block before the model sees it, and the request succeeds without that reasoning.
- This matters only if you store conversations and replay them through a different account, for example a service that serves several customers from one conversation store. Replay each conversation through the account that produced it.

## Migrating to Claude Fable 5.1 from Claude Opus 4.8 or earlier

Source: Models.md > Claude Fable 5.1 and Claude Mythos 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Opus 4.8 or earlier > Update your model name, Migration checklist.

On Claude Opus 4.7 or earlier, start with the matching Claude Opus 5.5 migration guide section (see `model-details-legacy.md`), then work through this checklist:

- If your organization has a zero data retention (ZDR) arrangement, confirm eligibility first: Fable 5.1 and Mythos 5.1 aren't available under ZDR unless expressly authorized by Anthropic. Claude Opus 4.8 is available under ZDR.
- Update the model name from `claude-opus-4-8` to `claude-fable-5-1` (or `claude-mythos-5-1`, which offers the same capabilities to verified organizations).
- Remove any `thinking: {type: "disabled"}` configuration and revisit `max_tokens`. Requests without a `thinking` field run with adaptive thinking.
- Update response parsing that reads content by position, such as `content[0].text`: a response can now start with `thinking` blocks, so select content blocks by `type` instead.
- Replace forced `tool_choice` (`any` or `tool`) with `auto` plus an explicit instruction (`user` turn or mid-conversation system message) and `strict: true` tools, or with JSON outputs.
- Pass `thinking` blocks back unchanged and treat their text as display-only. Fable 5.1 reads Opus 4.8's thinking blocks, so a conversation that moves onto `claude-fable-5-1` keeps its earlier reasoning. Opus 4.8 can't read Fable 5.1's blocks.
- If your code builds the `messages` array itself, check whether it edits earlier turns. Integrations written for Opus 4.8 and earlier often truncate old turns, strip or rebuild earlier messages, or refresh the `system` prompt each request, and Opus 4.8 never objected. On `claude-fable-5-1` each of those invalidates later thinking blocks.
- Handle `stop_reason: "refusal"`, read `stop_details.category`, and consider `fallbacks: "default"` (beta).
- Apply the preserved-thinking, history-editing, behavior, per-message effort, and progress-update items from the Claude Fable 5 checklist (see `model-details-fable-5-1.md`).
- Re-evaluate `effort` (start at `high`), review prompts near the 512-token caching minimum (1,024 tokens on Claude Opus 4.8), and re-baseline cost and latency. Per-token pricing differs, and thinking tokens are billed as output tokens, so workloads that ran without thinking on Opus 4.8 can produce more output tokens per request.

## Computer use: moving an integration to the toolset

Source: Models.md > Claude Haiku 5.5 migration guide > Move computer use to the toolset.

- Drop the `computer-use-2025-01-24` beta header and replace the `tools` entry with `{"type": "computer_toolset_20260801"}`.
- Update the agent loop: dispatch on each member `tool_use` block's `name` and `toolset_name` rather than on `input.action`, handle every such block in a turn, and echo `toolset_name` on results.
- Zoom is on by default in the toolset. If your environment doesn't implement it, add `"configs": {"zoom": {"enabled": false}}`.
- If you send the `fine-grained-tool-streaming-2025-05-14` beta header, remove it: alongside a toolset entry, it returns a 400 error.

## Code from Claude 4.1 or earlier: stop reason and legacy headers

Source: Models.md > Claude Opus 5.5 migration guide > Migrating from Claude 4.1 or earlier > Additional breaking changes (Handle the `model_context_window_exceeded` stop reason), Additional recommended changes (Remove legacy beta headers). The full checklist for this starting point is in `model-details-legacy.md`.

- Claude 4.5 and later models return a `model_context_window_exceeded` stop reason when generation stops because of hitting the context window limit, rather than the requested `max_tokens` limit. Update your application to handle this stop reason.
- Remove `token-efficient-tools-2025-02-19` and `output-128k-2025-02-19`. All Claude 4 and later models have built-in token-efficient tool use, and these headers have no effect.
