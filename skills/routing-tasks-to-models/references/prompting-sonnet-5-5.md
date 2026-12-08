# Prompting Claude Sonnet 5.5

Compiled 2026-10-10 from the platform page "Prompting Claude Sonnet 5.5" and the Sonnet 5.5 "What's new" and migration pages (see `sources.md`). Existing Sonnet 5 prompts should perform well without changes, and the Sonnet 5 patterns (`prompting-legacy-models.md`, section 4) remain a reasonable starting point for Sonnet 5.5. The page says: "For the hardest long-horizon work, an Opus model is the better choice."

## Contents

- At a glance
- Effort guidance
- Running without up-front thinking (`between_tools`)
- Progress updates between tool calls
- Rewrite rules by symptom
- Refusals

## At a glance

| Item | Value (source: Sonnet 5.5 pages) |
|---|---|
| API ID | `claude-sonnet-5-5` |
| Default effort | `high` on the API; `medium` for well-specified agentic coding; `medium` or `low` for chat and latency-sensitive work |
| Thinking | Adaptive by default; `between_tools` (no up-front thinking) accepted at `high` or below; `disabled` not accepted |
| Must not | Prefill (400); forced `tool_choice` (400); non-default sampling parameters (400); edit earlier turns; ask for reasoning in the response (`reasoning_extraction`); put your own instructions inside `tool_result` |
| `max_tokens` | 128,000 for agentic coding, and stream |

Source: How to prompt each model.md > Prompting Claude Sonnet 5.5; Models.md > Sonnet 5.5 > Breaking changes.

## Effort guidance

Effort levels are recalibrated from Sonnet 5; run a fresh sweep. Start at `high` unless the workload is agentic or latency-sensitive. Agentic coding and multistep tool use: `medium` for well-specified tasks, `high` for harder or longer ones. Chat: `medium` or `low`, because higher effort delays the first token. At `low` it keeps thinking short and can skip verifying a change; at `low` and `medium` on long agentic tasks it is more likely to stop and check in. From `medium` up it thinks briefly before almost every reply, even a greeting; asking it to think less in the system prompt does not reliably work, so lower effort instead. At `low` it skips thinking on most simple requests. Reserve `xhigh` and `max` for measured gains; `between_tools` is not accepted there.

Changing the top-level `effort` between requests invalidates the prompt cache. To change effort partway through a conversation, use a per-message effort change (beta), which keeps the cache. A change holds for every later turn until another one replaces it. Example: in an interactive session at `low`, add a change to `high` before the user's hard problem and a change back to `low` after Claude answers it. Per-message effort changes need adaptive thinking; with `between_tools` they return 400.

Source: How to prompt each model.md > Prompting Claude Sonnet 5.5 > Calibrate effort.

For latency-sensitive interfaces, stream responses: the model starts sending its response before the full output is complete, which can significantly improve perceived responsiveness, and you can update the interface or do other work as output arrives.

Source: Test and evaluate and guardrails.md > Reducing latency > 3. Stream responses.

## Running without up-front thinking (`between_tools`)

- Send `thinking: {"type": "between_tools"}` instead of `"disabled"`. It is the lowest thinking setting on this model, is available on every platform that offers Sonnet 5.5, and needs no beta header. Sending `"disabled"` returns a 400 `invalid_request_error` whose message points to `between_tools`.
- Accepted at `low`, `medium`, and `high`. At `xhigh` or `max` it returns 400; to run there, use adaptive thinking (omit `thinking` or send `{"type": "adaptive"}`, which is equivalent).
- Effort cannot change mid-conversation: a per-message `output_config.effort` that differs from the level in effect returns 400. To vary effort per turn, use adaptive thinking.
- `between_tools` takes no other field: `display`, `budget_tokens`, or `block_binding` sent with it returns 400. Manual thinking budgets (`{"type": "enabled", "budget_tokens": N}`) also return 400.
- Remove any instruction that tells the model not to think. With `between_tools`, such instructions make it more likely that the model writes internal XML tags in its visible output.
- Read the response by block type. With adaptive thinking a response can begin with a `thinking` block (its `thinking` field empty under the default `display: "omitted"`); with `between_tools` it can begin with a progress-update `thinking` block. Do not assume the first content block is text.
- Pass `thinking` blocks back unchanged with the rest of the assistant turn. Notes longer than a sentence or two still come back as `thinking` blocks carrying a summary of the note; a block you send back gives the model the full note it wrote, not the summary.
- Without tools, the response is text only (as with `disabled` on Sonnet 5), and the model answers without thinking first. For tasks that need a few steps of working out, use adaptive thinking.

Source: How to prompt each model.md > Prompting Claude Sonnet 5.5 > Running without up-front thinking; Models.md > Sonnet 5.5 > Breaking changes > Turn off up-front thinking with `between_tools`.

## Progress updates between tool calls

Notes longer than a sentence or two that the model writes between tool calls come back as progress-update `thinking` blocks, empty at the default `display`. Shorter remarks stay `text`. On Sonnet 5 and earlier, all text between tool calls comes back as `text` blocks. No request fails, but a client that renders only `text` blocks goes quiet during long agentic turns; this matters most in chat interfaces and products where the user follows the work in real time.

- With adaptive thinking, set `display: "updates"` (beta, `thinking-display-updates-2026-08-18` header) to get the updates alone, or `"summarized"` to get them mixed with reasoning. Render each non-empty `thinking` block before the `tool_use` block that follows it.
- With `between_tools`, the notes come back with their summary text; no `display` field is needed (and sending one returns 400).
- For exact text partway through a long turn (a code snippet, a question it needs answered), give the model a simple tool for sending the user a message, tell it to use that tool only for such content, and declare it in the first request so the `tools` list does not change later.
- Remove older instructions such as "hold all findings for the final response". For updates at predictable points (a line on what it is about to do before its first tool call, a short recap at the end), say so in the system prompt; the model follows this. Set-point updates help most in human-in-the-loop work.
- If turns still go quiet too long, have the harness count consecutive tool-calling steps with no user-facing text or progress update. After several in a row (for example five), append a one-turn reminder after the latest tool results as a turn-scoped system message (beta), with text like:

> The user hasn't heard from you in a while — say in a few words what you're doing, then continue.

- If the turn stays quiet, stop sending reminders after the second or third: frequent harness text after tool results can make the model suspect a prompt injection. Leave each reminder in `messages` on later requests; because it is appended rather than inserted and later deleted, the prompt cache and preserved thinking stay intact. At `high` effort, with a send-to-user tool available, the reminder led the model to update the user more often and shortened its longest silent stretches, with no measurable change in task quality (Anthropic testing).

Source: How to prompt each model.md > Prompting Claude Sonnet 5.5 > User-facing progress updates; Models.md > Sonnet 5.5 > Text between tool calls is returned in thinking blocks.

## Rewrite rules by symptom

Source: How to prompt each model.md > Prompting Claude Sonnet 5.5 (sections named under each rule).

### The model checks in before a coding task is done
On agentic coding tasks at `low` and `medium` effort, the model sometimes checks in before the work is done: it might pause to confirm a plan, ask a question it could answer itself, or stop after one part of a multipart task to ask whether to continue. Try a higher effort level first. To keep it working without changing effort, add to the system prompt:

> Keep working until everything the user asked for is done, and only stop to ask when you can't go on without the user or before a risky step.
>
> When the work the user asked for is done and checked, stop and report. Don't add features, tests, files, docs or refactors that weren't asked for. If you think one would help, mention it at the end instead of doing it.

With this prompt the model carries more of the work through at `low` and `medium`, so sessions at those levels run longer and cost more. The prompt does not replace your own rules about risky or irreversible actions; keep those in the system prompt. (Steer initiative and scope)

### Unrequested tests, docs, or supporting files
The model tends to add tests, documentation, and small supporting files that fit the repository's conventions, even when not asked. It does this at every effort level, and more at higher effort. The requested change itself stays close to what was asked, and most teams will welcome the additions. If you prefer changes limited to what was explicitly requested, add only the second paragraph above ("When the work the user asked for is done..."). At `xhigh` and `max` that paragraph reduces these additions and makes changes smaller overall. (Steer initiative and scope)

### Extra review rounds at `xhigh` or `max`
At these levels the model can start its own review and verification rounds after finishing, sometimes with subagents if the harness provides them, and can make related fixes it noticed along the way. Run routine work at `high` or below, where this is rare. To keep the thoroughness but direct it to the task, add:

> When the work the user asked for is done and its checks pass, stop and report. Don't start extra rounds of review or hardening on your own, and don't launch reviewer subagents unless the user asked for a review. If you think a deeper review is worth doing, say so at the end.

In testing on coding tasks at `max`, this stopped the model launching reviewer subagents and cut session cost by about a third, with no change in quality. It makes self-started review rounds by the main agent less frequent but does not remove them entirely. (Steer initiative and scope)

### Open-ended requests balloon
On a request like "show me what you can do with this", the model can start building a presentation, report, or video when only ideas were wanted. If you want ideas or a plan first, say so in the request, or add to the system prompt:

> When the user asks for ideas, options or a plan, give them that and stop. Don't start building or changing anything until they say to go ahead.

(Steer initiative and scope)

### Thinking off today
Switch to `between_tools` and follow "Running without up-front thinking" above. Use adaptive thinking for reasoning tasks without tools.

### JSON answers to reasoning tasks are wrong or do not parse
On tasks that need a few steps of working out (totaling figures, applying a rule, ranking items), the model often answers without thinking first, especially at `low` and `medium`. (Reasoning tasks with JSON output)
- Use structured outputs where available; the response text is then schema-matching JSON with nothing to parse, so the model can work the problem out only in its thinking.
- Ask it to think first: with adaptive thinking, add "Think the problem through before you answer." to the end of the system prompt. At `high` this brings accuracy close to `xhigh` for a modest increase in output tokens; at `low` and `medium` it raises accuracy, though not to `high`, with a larger increase in output tokens.
- Or use `xhigh` with adaptive thinking: highest accuracy on these tasks even without the line, with more output tokens than `high`.
- Use adaptive thinking, not `between_tools`: without tools, `between_tools` means no thinking, the line has no effect, and accuracy is lower. Splitting into two requests (one for the answer, one for the JSON) gave high accuracy and JSON compliance in testing, but at very high cost and latency.
- With structured outputs at `low` and `medium`, the model occasionally keeps thinking until `max_tokens` (almost never at `high` and above). Treat any `stop_reason: "max_tokens"` response as failed, even if its text holds valid JSON, and retry. Set `max_tokens` high enough for thinking and JSON, but no higher than you are willing to spend on one attempt.
- Without structured outputs, ask for JSON in the prompt; the model often works the problem in the text and writes the JSON at the end. Parse the last JSON value: read only `text` blocks; treat `max_tokens` stops as failed; starting at each `{` or `[`, try to parse a value, and when one parses continue from its end so nested values are not counted on their own; keep the last value found. Do not take everything from the first `{` to the last `}`, because the model occasionally writes a draft before its final JSON. For several values in a row (one record per line), keep the last run of values separated only by spaces, commas, or line breaks. Check the expected fields and retry once if they are missing. In testing this made nearly every response usable without changing accuracy.
- Also consider `xhigh` with adaptive thinking: the model works it out in thinking and nearly always returns the JSON alone; total output tokens stay about the same as at `high`.

### Answers from training knowledge when a search would catch changes
Remove tool-discouraging language such as "only use tools when strictly necessary" or "minimize tool calls". If the product gives the model a search tool, add:

> Use the search tool to check specifics that may have changed since your training, such as what is allowed, required or charged, even when you feel confident. For researched work such as a report or a comparison, gather current sources rather than writing from your training knowledge.

This matters most for research and support products. (Tool use in chat and knowledge work)

### Mid-turn user messages are ignored or treated as injected
Sonnet 5.5 is trained to resist indirect prompt injection, so a genuine user message arriving right after tool results (as a mid-conversation system message directly after a tool result, or inside a `tool_result` block) can be treated as injected: the model tells the user the tool result held text posing as them, and ignores the message or asks for confirmation. Per-step token countdowns, users typing mid-turn, and per-step harness instructions after tool results all cause it; if your own occasional reminder triggers it, send the reminder less often. (Mid-turn user messages)
- Never put user text inside a `tool_result` block; the model misreads that placement most often.
- Deliver mid-turn user input as a text block in the user message that carries the `tool_result` blocks, after the last `tool_result`.
- Keep harness notices in a separate mid-conversation system message after the user's words. Never put a notice and the user's words in the same block.
- In interactive sessions where users can type mid-turn, add no token or budget countdown after tool results. Task budgets (beta) add a similar countdown but have not been seen to cause this misread; if you see it with a task budget set, try the session without one.

General rule for all models: Claude treats tool-result content as untrusted data, so your own instructions placed there may be ignored or flagged as a potential injection. Send them in a `user` turn after the `tool_result` block, or, on supported models, in a mid-conversation system message. Source: Test and evaluate and guardrails.md > Mitigate jailbreaks and prompt injections.

### Code changes reported done without a test or build run (common at `low`)
On agentic coding tasks the model generally checks its work before reporting a change done. At `low` it sometimes reports a change done without running a check that exercises it, for example skipping the project's tests because the project's dependencies aren't installed. If you see changes reported complete without test or build output in the transcript, add this paragraph, or one like it, to the system prompt. At `low` it makes skipped or superficial checks rare, with no measurable change in task quality and only a slightly higher cost per task:

> When you change code that can be run, built, or type-checked, run a real check that exercises the change before reporting it done: the project's tests, type-checker, or build, or the changed command itself. A syntax-only check, or a check command that failed to start, does not count; if all that is missing is the project's declared dependencies, install them with its own package manager and lockfile (e.g. npm install, pip install -r requirements.txt), never via sudo or the system package manager, unless told not to. Only if no real check can run here, say which one you did not run and why instead of reporting the change as done.

(Verification on coding tasks)

For web apps, unit tests or curl commands against a development server were not enough: in Anthropic's long-running-agent harness, Claude made changes, tested that way, and marked features complete without recognizing they did not work end-to-end. Once explicitly prompted to use browser automation tools and do all testing as a human user would, it mostly verified features end-to-end well; giving it these testing tools dramatically improved performance, because it could find and fix bugs not obvious from the code alone. Self-verify all features and mark a feature "passing" only after careful testing. The article's experiments ran Opus 4.5 on the Claude Agent SDK, not Sonnet 5.5. Source: effective-harnesses-for-long-running-agents > Testing; failure-modes table.

### Tool calls with wrong letter case or a slightly different parameter name
The model occasionally calls a declared tool by a name that differs only in letter case (such as `bash` for `Bash`), or passes a known parameter under a slightly different name. Do not treat such a call as a fatal error; have the harness do one of two things:
- Accept the call when the match is unambiguous, even if the letter case is wrong.
- Return a `tool_result` with `is_error: true` that states the exact expected name. The model usually corrects the call on its next turn.

(Tolerant tool-call handling)

### Dense charts or drawings
Give the model a tool to crop, zoom, or run code on the image. On charts the tools help at every effort level; on technical drawings only from `high` up, and most at `xhigh` and `max`. On charts, tools help more than effort: in testing, with tools at `high` the model read charts more accurately than without tools at `max`, at a fraction of the cost. (Tools for complex visual inputs)

## Refusals

Categories `cyber`, `bio`, `frontier_llm`, `reasoning_extraction`, `general_harms`; server-side fallback retries `cyber` and `frontier_llm` on Sonnet 5 only.

Source: How to prompt each model.md > Prompting Claude Sonnet 5.5 > Safeguard refusals; Models.md > Sonnet 5.5 > Safety classifiers and fallback.
