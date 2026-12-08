# Legacy model details

Compiled 2026-10-10 from the platform pages "Prompting Claude Fable 5", "Prompting Claude Opus 5", "Prompting Claude Opus 4.8", and "Prompting Claude Sonnet 5" (How to prompt each model.md), and "Models overview", "Optimizing for cost and intelligence", the Fable 5.1 and Sonnet 5.5 overviews, and the Fable 5.1, Opus 5.5, and Sonnet 5.5 migration guides (Models.md). See `sources.md`.

## Contents

- Claude Fable 5
- Claude Opus 5
- Claude Opus 4.8
- Claude Sonnet 5
- Computer use on Opus 4.8 and Sonnet 5
- Thinking and request defaults on older models
- Context window size in words
- Model IDs and endpoints on other platforms
- Migrating from a legacy model to Opus 5.5: checklist by starting model
- Migrating from Sonnet 4.6 or earlier, or Haiku 4.5, to Sonnet 5.5: checklist by starting model
- Sonnet 5.5 migration details for Sonnet 4.6 and earlier
- How measured numbers involving legacy models were produced

Read this file when the user stays on, or migrates away from, an older model (Fable 5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Opus 4.5 or earlier, Sonnet 5, Sonnet 4.6, Sonnet 4.5, Sonnet 4, Claude 3.7 Sonnet, Haiku 4.5), or asks what a legacy model can do, how it handles thinking, or how a measured number involving it was produced. Prompting rules for these models are in `prompting-legacy-models.md`; the summary table is in `model-facts.md` section 8.

## Claude Fable 5

Source: How to prompt each model.md > Prompting Claude Fable 5 > Capability improvements; Models.md > Claude Fable 5.1 migration guide > Migrating to Claude Fable 5.1 from Claude Fable 5 > Update your model name.

- API ID: `claude-fable-5`. To migrate, replace it with `claude-fable-5-1`, or with `claude-mythos-5-1` for Claude Mythos 5.1, which offers the same capabilities to verified organizations.
- Compared with Claude Opus 4.8, Fable 5 shows improvement in:
  - Long-horizon autonomy: sustains productive output over extended periods, completing multiday, goal-directed runs with strong instruction retention across long, complex tasks.
  - First-shot correctness on complex, well-specified problems: early testers reported single-pass implementations of systems that previously took days of iteration.
  - Vision: interprets dense technical images, web applications, and detailed screenshots with substantially higher accuracy, often while using fewer output tokens, and is trained to use bash and crop tools to handle flipped, blurry, or noisy images.
  - Enterprise workflows: follows instructions, stays in scope, and produces professional-grade output on financial analysis, spreadsheets, slides, and documents.
  - Code review and debugging: bug-finding recall (outside the cybersecurity domains the safety classifiers cover) is noticeably higher than Opus 4.8, including search across codebases and repository history.
  - Navigating ambiguity: performs well when given complex, multithreaded requests and asked to determine next steps.
  - Delegation and collaboration: significantly more dependable at dispatching and sustaining parallel subagents, and reliably manages ongoing communication with long-running subagents and peer agents.
- Beyond these, Fable 5 is generally more capable than prior models on almost all tasks.

## Claude Opus 5

Source: How to prompt each model.md > Prompting Claude Opus 5 > introduction; Capability improvements.

- Built for complex agentic coding and enterprise work, with particular strengths in long-horizon agentic tasks. It performs well out of the box on existing Claude Opus 4.8 prompts.
- Compared with Opus 4.8, the improvements most relevant to prompting (code review and lower-effort efficiency are in `prompting-legacy-models.md`):
  - Agentic coding: strongest on difficult coding tasks (multi-file features, larger refactors, end-to-end feature work). It completes full tasks rather than leaving stubs or placeholders, and performs best when given the complete task specification up front and left to run. It also performs well on easier tasks like single-turn edits, where the difference from prior models is smaller.
  - Vision: strong on chart, document, and diagram understanding, and on UI and frontend visual replication. Re-validate any prompt-side vision workarounds tuned for prior models; they may no longer be needed. Vision performance is strongest when the model has tools to iteratively analyze, crop, and visually verify its work, and tool use is a more cost-effective lever than thinking alone.
  - Long-context work: 1M token context window as both the default and the maximum; instruction following, tool calling, and reasoning stay consistent throughout the window.
  - Office and document tasks: generates and works with complex, multi-sheet spreadsheets with non-trivial formulas, and produces well-structured slide decks. Prompt it with any specific styles or templates it needs to follow.
  - Multi-agent coordination: coordinates teams of subagents well, with effective writer-verifier patterns and few cases of agents overwriting each other's work. For cost-sensitive workloads, cap delegation.

## Claude Opus 4.8

Source: How to prompt each model.md > Prompting Claude Opus 4.8 > introduction and Note.

- Particular strengths in long-horizon agentic work, knowledge work, vision, and memory tasks. It performs well out of the box on existing Claude Opus 4.7 prompts.
- It shares the API parameter changes made since Opus 4.7: the 1M context window as the default, and mid-conversation system messages.
- Computer use: see the section "Computer use on Opus 4.8 and Sonnet 5".

## Claude Sonnet 5

Source: How to prompt each model.md > Prompting Claude Sonnet 5 > introduction.

- Particular strengths in coding and agentic tasks. It performs well out of the box on existing Claude Sonnet 4.6 prompts.
- Computer use: see the next section. Prompting rules (verbosity, effort, thinking) are in `prompting-legacy-models.md` section 4.

## Computer use on Opus 4.8 and Sonnet 5

Source: How to prompt each model.md > Prompting Claude Opus 4.8 > Computer use; Prompting Claude Sonnet 5 > Computer use.

The two pages say the same thing for both models:

- Supports the `computer_toolset_20260801` toolset (on the Claude API and Google Cloud) and the earlier `computer_20251124` tool version. The current models do not accept `computer_20251124` on the Claude API and Google Cloud (see `model-facts.md` section 4).
- On the Claude API and Google Cloud, also supports the browser use tool (`browser_toolset_20260801`) for tasks inside webpages.
- Computer use works across resolutions, up to a maximum of 2576px / 3.75MP. Internal computer use testing shows that sending images at 1080p gives a good balance of performance and cost. For particularly cost-sensitive workloads, 720p or 1366×768 are lower-cost options with strong performance.
- Run your own tests to find the right settings for your use case; experimenting with effort settings can also help tune the model's behavior.

## Thinking and request defaults on older models

Source: Models.md > Claude Opus 5.5 migration guide > Migrating to Claude Opus 5.5 from Claude Opus 4.7; Migrating to Claude Opus 5.5 from Claude Opus 4.6 and earlier Opus models; Claude Sonnet 5.5 migration guide > Thinking runs by default; Handle thinking in responses; Turn off up-front thinking.

Opus line:

- Opus 4.7 (`claude-opus-4-7`): like Opus 4.8, it accepts `thinking: {"type": "disabled"}`, forced tool choice, and the `computer_20251124` tool. It defaults to `high` effort and runs without thinking unless you ask for it. It rejects `role: "system"` in `messages` with a 400 error. Fast mode is not available on it: requests with `speed: "fast"` return an error. It supports neither the `computer_toolset_20260801` toolset nor the browser use tool. It returns the `stop_details` object on refusals, as Opus 5.5 does.
- Opus 4.6 (`claude-opus-4-6`): like Opus 4.7, it accepts `thinking: {"type": "disabled"}`, forced tool choice, and the `computer_20251124` tool. It defaults to `high` effort and runs without thinking unless you ask for it.
- Opus 4.5 and earlier Opus models: also accept `thinking: {"type": "disabled"}` and forced tool choice, and run without thinking unless you ask for it.

Sonnet and Haiku line:

| Model | Thinking on a request with no `thinking` field | `thinking.type` values accepted | Default `display` |
|---|---|---|---|
| Sonnet 5 | On | `"adaptive"`, `"disabled"` | `"omitted"` |
| Sonnet 4.6 | Off | `"adaptive"`, `"disabled"`, `"enabled"` (deprecated) | `"summarized"` |
| Sonnet 4.5 and Haiku 4.5 | Off | `"disabled"`, `"enabled"` | `"summarized"` |

- Sonnet 5 turns thinking off with `thinking: {"type": "disabled"}`; Sonnet 4.6 and earlier models and Haiku 4.5 run without thinking by default.
- Code moving off a model that ran without thinking needs all three of: read content blocks by `type` (a response can begin with `thinking` blocks, so `content[0].text` breaks), pass `thinking` blocks back unchanged in tool-use loops, including empty ones, and revisit `max_tokens` (it covers thinking plus text, and thinking tokens are billed as output tokens). Code from Sonnet 5 likely has the first two.

## Context window size in words

Source: Models.md > Models overview > Compare models (Context window note); Claude Fable 5.1, Claude Opus 5.5, and Claude Sonnet 5.5 overviews > How it compares (Context note).

- 1M tokens is roughly 555k words or 2.5M Unicode characters on the current tokenizer (introduced with Claude Opus 4.7). Models before that tokenizer fit about 750k words in 1M tokens.
- 200k tokens is roughly 150k words.

## Model IDs and endpoints on other platforms

Source: Models.md > Models overview > Compare models (Amazon Bedrock ID, Google Cloud ID, Microsoft Foundry ID, Claude Platform on AWS ID notes).

- Amazon Bedrock: the listed ID is the one on Bedrock's Messages-API endpoint (Claude Opus 4.7 and later, plus Claude Haiku 4.5); a model offered only through Bedrock's InvokeModel integration shows that ID instead. Bedrock offers global endpoints (dynamic routing) and regional endpoints (guaranteed data routing) for Claude Sonnet 4.5 and later, and sets its own lifecycle dates.
- Google Cloud: offers global, multi-region, and regional endpoints, and sets its own lifecycle dates.
- Microsoft Foundry: deployments default to the Claude API model ID (the alias, where one exists); send the deployment name. Foundry follows the Claude API lifecycle schedule.
- Claude Platform on AWS: uses the Claude API model IDs (the dateless form where the Claude API has an alias), not Bedrock-style IDs, and follows Anthropic's first-party model lifecycle.

## Migrating from a legacy model to Opus 5.5: checklist by starting model

Source: Models.md > Claude Opus 5.5 migration guide > Migration checklist by starting model; Migrating to Claude Opus 5.5 from Claude Opus 4.8 > Recommended changes; Migrating from Claude Opus 4.5 or earlier > Breaking changes, Recommended changes.

Work down the groups and stop after the one that names your current model: every item up to that point applies. On Opus 5, the first group is the whole list. On Sonnet 5, apply the first group and the last ("Sonnet 5 only").

Every starting model:
- Update the model ID to `claude-opus-5-5`.
- Remove `thinking: {"type": "disabled"}` and `thinking: {"type": "enabled", ...}`; choose an effort level instead.
- Set `effort` explicitly: the default is `medium`, where Opus 5's is `high`.
- Replace `tool_choice` types `any` and `tool` with `auto` plus strict tool use or structured outputs, or with `auto` alone on Amazon Bedrock.
- For computer use on the Claude API or Google Cloud, declare `computer_toolset_20260801` (no beta header) instead of `computer_20251124` and update the agent loop for the toolset. On Amazon Bedrock, keep `computer_20251124`.
- If a router or fallback can move a conversation from Opus 5.5 to another model, expect that model to run without Opus 5.5's thinking blocks (Fable 5.1 and Mythos 5.1 on the Claude API are the exception and keep them). Opus 5.5 reads thinking from Opus 5, from earlier Opus, Sonnet, and Haiku models, and, on the Claude API and Google Cloud, from Sonnet 5.5 and Haiku 5.5, but not from Fable or Mythos models.
- Read content blocks by `type`, and pass `thinking` blocks back unmodified in tool-use loops.
- If your interface renders text between tool calls, set `display: "updates"` (beta) or `"summarized"` and render the non-empty `thinking` blocks.
- If your code edits earlier turns, the `system` prompt, or `tools` mid-conversation, follow the Preserved thinking page.
- Handle `stop_reason: "refusal"` and configure fallback.
- Re-baseline cost and latency at your chosen effort level.
- If your code disabled thinking, revisit `max_tokens`, which covers thinking plus response text; at `xhigh` or `max` effort, start at 64k.

Opus 4.8 or earlier:
- Review workloads that ran without a `thinking` field: on Opus 5.5 they run with thinking, and thinking can't be disabled. Revisit `max_tokens` (a hard limit on thinking plus response text) and lower `effort` where you want less thinking. Thinking tokens are billed as output tokens, so these workloads can produce more output tokens per request.
- Verify that code parsing the `thinking` field treats it as display text only. Set `display: "summarized"` to receive readable summaries.
- Review prompts near the caching minimum: prompts of 512 tokens or more can create cache entries.
- If your organization has a Priority Tier commitment, plan capacity separately: Priority Tier is not supported on Opus 5.5.
- If you run at `xhigh` or `max` effort, raise `max_tokens` to at least 64k as a starting point.
- For agentic workloads, consider task budgets (beta) and mid-conversation tool changes (beta). Task budgets tell the model how many tokens it has for a full agentic loop and require the `task-budgets-2026-03-13` beta header. Mid-conversation tool changes add or remove tools between turns without invalidating prompt cache hits on earlier turns (changing the `tools` array itself invalidates the cached prefix); on the Claude API, send the `inline-tools-2026-09-15` beta header. An older beta header still works for changes that name a tool by reference, on the Claude API, Amazon Bedrock, and Google Cloud.

Opus 4.7 or earlier:
- Run a fresh effort sweep on your own evals rather than carrying over a setting tuned for an earlier model.
- Remove any context-window beta header.
- If you rebuild conversation history to update instructions, consider a mid-conversation system message instead, to preserve prompt cache hits.
- Verify your stop-reason handling reads `stop_details` on refusals.
- For fast mode, which Opus 4.7 rejects, set `speed: "fast"` with the `fast-mode-2026-02-01` beta header on the Claude API.

Opus 4.6 or earlier:
- Remove `temperature`, `top_p`, and `top_k` from request payloads.
- Replace `thinking: {"type": "enabled", "budget_tokens": N}` with `thinking: {"type": "adaptive"}` plus the effort parameter, or remove the `thinking` field entirely; adaptive thinking is always on.
- If your UI displays thinking content, explicitly opt in to thinking summarization.
- Re-benchmark end-to-end cost and latency under the updated tokenization; re-tune `max_tokens` for it, including compaction triggers; re-test any client-side token-count estimations.
- If your application sends images, re-budget for high-resolution image support: up to approximately 3x more image tokens per full-resolution image. Downsample before sending if you do not need the additional fidelity.
- If you consume pointing or bounding-box coordinates from the model, remove any scale-factor conversion: coordinates are 1:1 with actual image pixels on Opus 4.7 and later models.
- Review the behavior changes that began in Opus 4.7.
- If your product does legitimate security work, apply to the Cyber Verification Program for access to lower restrictions on cyber content.

Opus 4.5 or earlier:
- Remove any assistant-message prefills; Opus 4.6 already rejects them.
- Verify tool call JSON parsing uses a standard JSON parser. Opus 4.6 and later models may produce slightly different JSON string escaping in tool call arguments (for example, different handling of Unicode escapes or forward slash escaping). If you parse tool call `input` as a raw string, verify your parsing logic; standard JSON parsers (such as `json.loads()` or `JSON.parse()`) handle these differences automatically.
- Move from `client.beta.messages.create()` to `client.messages.create()` (in the CLI, from `ant beta:messages create` to `ant messages create`): adaptive thinking and effort need no beta namespace or beta headers.
- Remove the `effort-2025-11-24` beta header; the effort parameter does not require it.
- Remove the `fine-grained-tool-streaming-2025-05-14` beta header.
- Remove the `interleaved-thinking-2025-05-14` beta header: with adaptive thinking, interleaved thinking is automatic on every model that supports adaptive thinking.
- If you use structured outputs, move `output_format={...}` to `output_config={"format": {...}}`. `output_format` is deprecated and will be removed; using it anyway needs the `structured-outputs-2025-11-13` beta header, and without it the API returns a 400 error. The Python SDK (v1.0 and later) does not accept `output_format={...}` on `client.beta.messages.create()` or `count_tokens()`; the `output_format=Model` argument of the `parse()` and `stream()` helpers is unchanged.

Claude 4.1 or earlier:
- Update tool versions (`text_editor_20250728`, `code_execution_20260521`).
- Handle the `refusal` and `model_context_window_exceeded` stop reasons.
- Verify tool string parameter handling for trailing newlines.
- Remove legacy beta headers (`token-efficient-tools-2025-02-19`, `output-128k-2025-02-19`).
- Review and update prompts following prompting best practices.

Sonnet 5 only:
- If you rebuild conversation history to update instructions, consider a mid-conversation system message instead, to preserve prompt cache hits.
- Review prompts near the caching minimum: prompts of 512 tokens or more can create cache entries.

## Migrating from Sonnet 4.6 or earlier, or Haiku 4.5, to Sonnet 5.5: checklist by starting model

Source: Models.md > Claude Sonnet 5.5 migration guide > Migration checklist by starting model (Claude Sonnet 4.6 or earlier; Claude Sonnet 4.5 or earlier; Claude Sonnet 4 or earlier).

Work down the groups and stop after the one that names your model. On Haiku 4.5, apply every group except "Claude Sonnet 4 or earlier", ending with "Claude Haiku 4.5 only". This section records the three groups below; the other groups are not compiled here.

Sonnet 4.6 or earlier:
- Expect thinking on requests with no `thinking` field, and revisit `max_tokens`.
- Replace thinking budgets with an effort level.
- Remove non-default `temperature`, `top_p`, and `top_k` values.
- If you show thinking text, set `display: "summarized"`.
- Recount tokens, and re-budget image tokens.

Sonnet 4.5 or earlier:
- Replace assistant prefills.
- Parse tool call input with a standard JSON parser.
- On Amazon Bedrock, move computer use from `computer_20250124` to `computer_20251124`.
- Set `output_config.effort` explicitly.
- Remove any context-window beta header.
- Remove `interleaved-thinking-2025-05-14`, and replace `fine-grained-tool-streaming-2025-05-14` with `eager_input_streaming`.
- Move `output_format` to `output_config.format`.

Sonnet 4 or earlier:
- Update tool versions to `text_editor_20250728` and `code_execution_20260521`.
- Handle the `refusal` and `model_context_window_exceeded` stop reasons.
- Check tool string parameters for trailing newlines.
- Remove `token-efficient-tools-2025-02-19` and `output-128k-2025-02-19`.
- Review your prompts.

## Sonnet 5.5 migration details for Sonnet 4.6 and earlier

Source: Models.md > Claude Sonnet 5.5 migration guide > Migrating to Claude Sonnet 5.5 from Claude Sonnet 4.6 and earlier Sonnet models > Other changes; Migrating from Claude Sonnet 4.5 or earlier; Migrating from Claude Sonnet 4 or earlier.

Effort:
- From Sonnet 4.6: `xhigh` is new, and the effort levels are recalibrated (see Recommended changes in the Sonnet 5.5 migration guide).
- From Sonnet 4.5 (this subsection also covers Sonnet 4 and Claude 3.7 Sonnet): Sonnet 4.5 has no effort parameter. Set an effort level explicitly.

Sonnet 4 or Claude 3.7 Sonnet:
- Status: Claude Sonnet 4 is retired on the Claude API and still available on Amazon Bedrock and Google Cloud. Claude 3.7 Sonnet is retired.
- From either model, first apply every preceding section of the migration guide, then these changes:
  - Tool versions: use `text_editor_20250728`, with the tool name `str_replace_based_edit_tool` and no `undo_edit` command. Use `code_execution_20260521`.
  - Stop reasons: handle `refusal`. Claude 4.5 and later models also stop with `model_context_window_exceeded` at the context window limit.
  - Trailing newlines: Claude 4.5 and later models keep them in tool call string parameters.
  - Legacy beta headers: remove `token-efficient-tools-2025-02-19` and `output-128k-2025-02-19`.
  - Prompts: review them against prompting best practices.

## How measured numbers involving legacy models were produced

Source: Models.md > Optimizing for cost and intelligence > Audit prompts against the current model; Upgrade the model; Show the model elapsed time; Benchmarks referenced (14 Support-desk prompt-audit evaluation; 15 Data-file question set; 20 Terminal-Bench 3; 22 HLE; 23 Physics set).

These are Anthropic-internal runs, dated August to September 2026. Treat them as directional, and quote each with its caveat.

Prompt audit (support desk):
- Setup: an Anthropic-constructed set of 44 support tickets with deterministic grading, run in early August 2026 and reported on August 8, 2026, under six system prompts, each adding to the same clean prompt one pattern common in prompts written for Opus 4.8 and Sonnet 4.6. Each chart point (older model, newer model on the same prompt, newer model after the audit) is averaged over the six prompts and 44 tickets.
- Result: prompts written for Opus 4.8 cost 36% more per ticket on Opus 5 for no change in accuracy. Running the audit made Opus 5 14% cheaper than the unaudited version and more accurate (97% of tickets, up from 92%); that accuracy gain has a 95% confidence interval of 3 to 8 points. On the Sonnet 4.6 to Sonnet 5 migration, the audit took 14% off at the same accuracy; the Sonnet accuracy differences are within noise.

Data-file question set (the result, uploading a table instead of pasting it, is in `routing-and-effort.md`):
- Setup: an Anthropic-constructed set of 25 aggregate questions over a 1,862-row slice of a public liquor-sales CSV, with ground truth computed by pandas and exact-match grading, run August 19, 2026. The file arm uploads the CSV through the Files API and uses the `code_execution_20260120` tool.
- Conditions: run on Sonnet 5 and Opus 5 with thinking disabled (the in-context arm cannot complete at the default), a 4,000-token output cap, and no prompt caching; three runs per configuration.

Terminal-Bench 3 (the Opus 4.7, 4.8, and 5 upgrade-ladder results are in `routing-and-effort.md`):
- Setup: the benchmark's 74 tasks on Claude Managed Agents, with two custom tools (a shell and a file editor that the harness runs in each task's own container) in place of the platform's built-in tools, otherwise at the platform's default settings for external accounts; two runs per model at `high` effort, August 27 to 28, 2026. Each task's time limits are 2.5 times the benchmark's own (75 minutes to 20 hours per task, 5 hours for the median task). No general internet access.
- Caveats: the runs used Terminal-Bench version 3.0, and their scores are not comparable with the public Terminal-Bench leaderboard or with the Terminal-Bench 4.0 results in the Opus 5.5 system card, which come from runs in Claude Code at `max` effort. Scores are raw pass rates over the 148 attempts per model; single runs swing by 5 to 11 points. Costs are list-price billing re-priced request by request from usage records with the 5-minute cache lifetime. Opus 4.7 ended 11 of its 148 attempts at its output cap.

Elapsed-time changes on HLE and the physics set (the technique itself is in `context-engineering.md`; the agents ran on Opus 5.5, and older models served as graders):
- HLE setup: the first 500 questions of the September 10, 2025, release, images included, with the benchmark's own sources blocked from search; three attempts per question, run September 24, 2026. Opus 5 judges each answer against the reference answer (majority of three judgings); scores cover 493 questions. A production safety classifier stopped 3% to 4% of each configuration's attempts, and those attempts score 0; leaving them out changes no finding.
- HLE result: the changes cut a single agent's time by 14% and its cost by 9% on the typical question. With the Opus 5 judge the score showed no clear change (0.9 points lower, 95% interval 2.5 lower to 0.7 higher). With a second grader, Opus 4.6, the score with the changes was 1.9 points lower (95% interval 0.2 to 3.7 lower).
- Physics set setup: an internal set of 70 research-level physics problems adapted from the public CritPt benchmark, with problem statements corrected by expert reviewers. Opus 4.6 grades each answer with partial credit against expert reference solutions that aren't public, so the scores can't be compared with published results. Four attempts per problem, run September 24, 2026, with a Python tool, a shell, and a file editor in a sandbox with no network access and no search or fetch tools; no safety classifier stopped an attempt.
- Physics set result: the changes cut the typical problem's time by 7% and cost by 4%, and the score was 3.0 points lower (95% interval 0.4 to 5.6 lower). Average time fell 14%, all of it on one problem: the single agent's whole average time saving comes from one problem, on which the agent without the changes ran code for about half an hour per attempt. Without that problem, its average time is about the same with and without the changes.
