# Model details: Claude Opus 5.5

Compiled 2026-10-10 from Models.md (Claude Opus 5.5 overview; Claude Opus 5.5 migration guide; Optimizing for cost and intelligence) and How to prompt each model.md (Prompting Claude Opus 5.5). See `sources.md`.

## Contents

- Specifications and status
- Knowledge work and communication
- Migrating to Opus 5.5: tool choice
- Migrating to Opus 5.5 from Opus 5: test before production
- Migrating to Opus 5.5 from Opus 4.7 or earlier
- Migrating to Opus 5.5: high-resolution images
- Migrating to Opus 5.5 from Claude 4.1 or earlier: tool versions
- Prompt caching: choosing the cache duration
- DRACO elapsed-time measurement: setup and caveats

Read this file when the answer depends on Opus 5.5 detail that `model-facts.md` does not carry: its knowledge-work and communication strengths, its specification and status rows, moving code to it from Opus 5 or Opus 4.7 and earlier (tool choice, tool versions, images, fast mode, system messages), choosing a prompt-cache duration, or the setup behind the DRACO elapsed-time numbers.

## Specifications and status

Source: Models.md > Claude Opus 5.5 > Specifications > Capabilities; Availability.

- Reliable knowledge cutoff: Jun 2026. Training data cutoff: Jun 2026.
- Status: Active (latest).

## Knowledge work and communication

Source: How to prompt each model.md > Prompting Claude Opus 5.5 > Capabilities relevant to prompting.

- Knowledge work: much less likely to state an incorrect figure or cite the wrong source. Better at financial modeling tasks, such as building a financial model and one-page summary for a transaction, or finding and fixing errors in a valuation workbook.
- It catches details that are easy to miss in large inputs, such as a date in a long planning thread that falls on the wrong weekday, or a chart in a slide deck that does not match the underlying figures.
- The spreadsheets, slides, and documents it produces need less editing before you share them.
- Communication: its reports on agentic work, both the updates while it works and the summary when it finishes, say plainly what it did, what it found, and what it needs from you.

## Migrating to Opus 5.5: tool choice

Source: Models.md > Claude Opus 5.5 migration guide > Migration checklist by starting model > Every starting model; What's new in Claude Opus 5.5 > Breaking changes > Forced tool use is not supported.

- Replace `tool_choice` types `any` and `tool` with `auto` plus strict tool use or structured outputs, or with `auto` alone on Amazon Bedrock.
- For schema-valid JSON, keep `tool_choice: {"type": "auto"}` and set `strict: true` with strict tool use, or move the schema to structured outputs.
- To make the model call a tool rather than reply in text, say in the prompt when the tool applies.
- The same `tool_choice` validation applies to the token counting endpoint.

## Migrating to Opus 5.5 from Opus 5: test before production

Source: Models.md > Claude Opus 5.5 migration guide > Migrating to Claude Opus 5.5 from Claude Opus 5 > Recommended changes.

1. Re-run your effort sweep: effort is the only thinking control on Opus 5.5, and a request that omits `effort` now runs at `medium` (Opus 5's default is `high`). Step down where quality holds, and step up for the most demanding work.
2. Re-evaluate model-specific prompt instructions tuned for Opus 5's behavior; they may no longer be needed.
3. Test in a development environment before switching production traffic.

## Migrating to Opus 5.5 from Opus 4.7 or earlier

Source: Models.md > Claude Opus 5.5 migration guide > Migration checklist by starting model > Claude Opus 4.7 or earlier; Migrating to Claude Opus 5.5 from Claude Opus 4.7 > What changed.

Opus 4.7 accepts `thinking: {"type": "disabled"}`, forced tool choice, and the `computer_20251124` tool. It defaults to `high` effort and runs without thinking unless you ask for it. None of the items below is an additional breaking change; check them after you swap the model ID.

- Effort levels recalibrated: the token allocation behind each effort level changes on Opus 5.5 compared with Opus 4.7. The default is `medium`, where Opus 4.7's is `high`. Run a fresh effort sweep on your own evals rather than carrying over a setting tuned for an earlier model.
- 1M context window by default: Opus 5.5 serves the full 1M token context window with no beta header. If your client passes a context-window beta header for compatibility with older models, remove it.
- Mid-conversation system messages: on the Claude API, Amazon Bedrock, and Google Cloud, Opus 5.5 accepts `role: "system"` messages immediately after a user turn in the `messages` array, subject to the placement rules. Use the top-level `system` field for instructions that apply from the start. Opus 4.7 rejects `role: "system"` in `messages` with a 400 error. If you rebuild the full message history to update instructions, consider switching to a mid-conversation system message: it simplifies that code and preserves prompt cache hits on earlier turns.
- Refusal stop details: Opus 5.5 returns a `stop_details` object naming the refusal category alongside `stop_reason: "refusal"`. Opus 4.7 returns the same object, so this matters only if your stop-reason handling does not read it yet; verify that it does. No beta header is required, and there is no opt-out. Opus 5.5 declines in more categories.
- Fast mode: Opus 5.5 supports fast mode (research preview) on the Claude API. Opus 4.7 rejects it: requests with `speed: "fast"` return an error. To use it, set `speed: "fast"` with the fast mode beta header (see `prompting-opus-5-5.md` > API notes for builders).
- Computer use toolset and browser use tool: on the Claude API and Google Cloud, Opus 5.5 supports computer use as the `computer_toolset_20260801` toolset and the browser use tool for tasks inside webpages. Opus 4.7 supports neither. On those platforms Opus 5.5 does not accept the earlier `computer_20251124` tool.

## Migrating to Opus 5.5: high-resolution images

Source: Models.md > Claude Opus 5.5 migration guide > Migrating to Claude Opus 5.5 from Claude Opus 4.6 and earlier Opus models > Behavior changes.

Opus 4.7 was the first Claude model with high-resolution image support; the migration guide lists it as a change to plan for when moving to Opus 5.5 from Opus 4.6 or earlier.

- Maximum image resolution is 2,576 pixels on the long edge, up from 1,568 pixels on prior models. The docs say this is particularly valuable for computer use, screenshot understanding, and document analysis.
- Support is automatic: no beta header or client-side opt-in.
- Full-resolution images can use up to approximately 3x more image tokens than on prior models (up to 4,784 tokens per image, against the previous cap of roughly 1,600). Re-budget `max_tokens` and cost expectations for image-heavy workloads, or downsample before sending if you do not need the extra fidelity.
- Pointing and bounding-box coordinates returned by the model are 1:1 with actual image pixels (the guide states this for Opus 4.7), so no scale-factor conversion is required.

## Migrating to Opus 5.5 from Claude 4.1 or earlier: tool versions

Source: Models.md > Claude Opus 5.5 migration guide > Migrating from Claude 4.1 or earlier > Additional breaking changes > Update tool versions.

This is a breaking change when migrating from Claude 3.x models.

- Text editor: use `text_editor_20250728` with the name `str_replace_based_edit_tool` (replacing `text_editor_20250124` / `str_replace_editor`). Remove any code that uses the `undo_edit` command.
- Code execution: upgrade to `code_execution_20260521`.
- Computer use: on the Claude API and Google Cloud, Opus 5.5 accepts computer use only as the `computer_toolset_20260801` toolset; the earlier `computer_20250124` and `computer_20251124` tools are rejected there.

## Prompt caching: choosing the cache duration

Source: Models.md > Optimizing for cost and intelligence > Start here; Cache repeated context > Pick the cache duration. The percentages are Anthropic-internal measurements on a triage job; directional, not guarantees. Write prices and keep-alive measurements are in `model-details-platform.md` > Prompt caching: keep-alive versus the 1-hour duration.

- A miss on either duration bills the whole prefix at the write price instead of the read price, so the 1-hour duration pays off once a few turns per session follow a pause between 5 minutes and an hour.
- To decide, count the gaps between consecutive requests in a conversation:
  - More than about 1 gap in 20 falls between 5 minutes and an hour, and gaps over an hour are rare: use the 1-hour duration. On Opus 5.5, when only 1 or 2 gaps in 20 fall in that range and none lasts more than about half an hour, keep the 5-minute cache warm instead with keep-alive requests.
  - Turns arrive seconds apart: stay on the 5-minute default. When nothing paused, it cost 15% less than the 1-hour setting on Claude Sonnet 5 and about 15% to 18% less on Opus 5.5.
  - Gaps over an hour are common: stay on the default. A gap over an hour expires both durations, and the 1-hour setting then re-writes the prefix at its higher write price. Of your pauses longer than 5 minutes, if about 60% or more also run past an hour, stay on the default; the 1-hour duration pays only when at least about 40% of long pauses end within the hour.
- On Sonnet 5 and Opus 5.5, the 1-hour cache became the cheaper setting once about 1 turn in 30 followed a pause, so the 1-in-20 rule leaves a margin. Accuracy stayed within run-to-run noise in every cell.

Measurement setup and limits (Source: Models.md > Optimizing for cost and intelligence > References (16. Cache duration measurement)):

- The Opus 5.5 cells ran September 19 and 20, 2026, at `medium` (the default) and at `high`, with `max_tokens` raised to 4,096 at both effort levels.
- Job and harness: the 20-issue triage job on the Messages API, run on Claude Sonnet 5 on August 23, 2026, and on Opus 5.5 with the same harness (for Opus 5.5, a port of it that sends the same request bodies). Three runs per cell; accuracy against the same gold labels.
- Pause schedules (pauses inserted before a randomly chosen share of turns): none, 5%, 10%, and every turn at 6 minutes on all 20 issues on both models; every turn at 2 minutes on Claude Sonnet 5 only; 20-minute and 45-minute pauses on a 5-issue subset on both models.
- Claude Opus 5's keep-alive figures come from the same job on August 23, 2026, with `max_tokens` raised to 4,096, on the same schedules except the 2-minute and 45-minute pauses.
- In the 5% cell (5% of turns paused), the 5-minute and 1-hour settings tied on Sonnet 5, because that draw's pauses fell on small prefixes; on Opus 5.5 they nearly tied.
- Opus 5.5's time to first token after a pause was not measured.

## DRACO elapsed-time measurement: setup and caveats

Source: Models.md > Optimizing for cost and intelligence > References (21. DRACO). The results are in `routing-and-effort.md` > Elapsed-time signals.

- Benchmark: DRACO (Perplexity, arXiv:2602.11685, 2026): 100 research tasks across 10 domains, graded against expert-written rubrics of about 40 weighted criteria each; the score is the weighted share of criteria met, 0 to 100.
- Configurations, all on the Claude API with Opus 5.5, default adaptive thinking, production safety classifiers on, and `max_tokens` 128,000 with streaming: a single agent at `medium` (the default) and at `low`; the single agent at `medium` with the "time matters" sentence and the elapsed-time clock; and a team at `medium` with and without them. The team is a lead agent that can start helper agents of the same model through a tool, with no cap on their number.
- Three attempts per task, four-hour limit per attempt, run September 24, 2026. Agents used harness-hosted search and fetch tools over an Anthropic web index, and Python and a shell in a sandbox with no network access.
- Time is given as a ratio between configurations, not in minutes, because the tools set part of the time and yours will run at a different speed. A typical-task figure is the median, over tasks, of each task's ratio. Cost covers model tokens at Opus 5.5 list prices with 5-minute prompt caching as a customer would be billed. Intervals are 95% bootstrap intervals over tasks.
- Claude Opus 5 grades the answers, so Opus 5.5 does not grade its own work; each score averages five judging runs.
- A production safety classifier stopped three attempts in each configuration, all on one task, scored 0; leaving that task out changes no finding.
- The runs passed each agent's tool use through an Anthropic-internal safety check that customer requests do not have, adding an unmeasured amount of time per request. The single agent without the changes made about twice as many requests, and the team about a third more, so the check probably makes the DRACO time savings look slightly larger.
