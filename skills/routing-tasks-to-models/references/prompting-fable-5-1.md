# Prompting Claude Fable 5.1 (and Mythos 5.1)

Compiled 2026-10-10 from the platform page "Prompting Claude Fable 5.1" and the Fable 5.1 "What's new" and migration pages (see `sources.md`). Existing Fable 5 prompts work unchanged; the page lists differences by observed symptom. Mythos 5.1 has the same capabilities and takes the same prompting.

## Contents

- At a glance
- Effort guidance
- Rewrite rules by symptom
  - The agent goes quiet during long tool-calling turns
  - Turn-scoped system messages (beta)
  - One tool call per turn in coding or computer-use loops
  - Prose runs dense
  - Too little formatting in chat
  - Summaries quote sources without marking them
  - The model stops to ask or hands back a plan instead of finishing
  - Unrequested fixes, extensions, or extra test files in coding
  - Answers from memory instead of searching at `low` effort
  - Whole-file rewrites
  - Long deliverables at `xhigh` or `max`
  - Client-side compaction
  - Tuning any compaction prompt (general guidance)
  - Conversation history: keep it append-only
  - Changing instructions and tools mid-session
  - Forced tool use returns 400
  - Safeguard false positives
  - Subagents
  - Vision

## At a glance

Source: How to prompt each model.md > Prompting Claude Fable 5.1; Models.md > What's new in Claude Fable 5.1 > Breaking changes; New features

| Item | Value (source: Fable 5.1 pages) |
|---|---|
| API ID | `claude-fable-5-1` |
| Default effort | `high`; sweep `low`, `medium`, `xhigh`, `max` on your own evals |
| Thinking | Adaptive, always on; `disabled` and `budget_tokens` return 400 |
| Must not | Prefill (400); forced `tool_choice` (400); non-default sampling parameters (400); edit earlier turns (invalidates thinking blocks); ask the model to write out its reasoning (`reasoning_extraction` refusal) |
| Progress text | Comes back as `thinking` blocks; set `display: "updates"` (beta, header `thinking-display-updates-2026-08-18`) to receive them |

## Effort guidance

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Consider all effort levels

Start at `high`. The docs say effort "is the primary control for trading off intelligence, latency, and cost" on this model. At `medium`, results roughly match Fable 5 at lower cost. At `low`, Fable 5.1 "is often competitive with Claude Opus and Claude Sonnet models on cost per task while scoring higher, so include it in the comparison wherever you'd otherwise run a smaller model at a higher effort level." Two effort-specific behaviors: at `low` it calls search and retrieval tools less often; at `xhigh` and `max` it can think for longer before writing a long deliverable.

## Rewrite rules by symptom

### The agent goes quiet during long tool-calling turns

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Ask for user-facing progress updates; Models.md > What's new in Claude Fable 5.1 > New features > Progress updates between tool calls (beta); Behavior differences > Changed from Claude Fable 5; Models.md > Migrating to Claude Fable 5.1 from Claude Fable 5 > Behavior changes > Fewer progress messages between tool calls; Migrating from Claude Opus 5 > What changed > Text between tool calls is returned in thinking blocks

Fable 5.1 writes fewer user-facing updates during long tool-calling turns than Fable 5, and its agentic coding summaries are shorter. This becomes more pronounced at higher effort and in longer tool chains. Users see the agent go quiet for minutes at a time, or get a final message that covers only the last step rather than the whole task.

1. Check that the client receives progress updates at all. On Claude Opus 5, text written between tool calls came back as `text` blocks; on Fable 5.1, as on Fable 5, it comes back as progress-update `thinking` blocks. Each update (what the model just found and what it does next) arrives as its own `thinking` block immediately before the tool call. Under the default `thinking.display` of `"omitted"` those blocks come back empty. Set `display: "updates"` (beta, header `thinking-display-updates-2026-08-18`) to receive the updates as text while reasoning stays hidden, and render each `thinking` block with non-empty text as a status line, between the `tool_use` blocks. `"summarized"` also returns the updates, mixed with summarized reasoning. If your interface renders these updates, set one of the two and also prompt for updates explicitly (step 3).
2. Remove prompt lines that suppress narration ("hold all findings for the final response") before adding anything.
3. If you still want more updates (for example in pair programming or other human-in-the-loop work), add a short system prompt line:

> Before you start, say in a line what you're about to do; brief updates while you work help the user follow along. Close with a short recap that stands on its own — what you found, what you did, and what's next — so a reader who only sees the last message has the full picture.

If the product collapses or hides tool output, tell the model. Otherwise it may run commands to "show" the user output that your UI never displays. Deliver the note as a turn-scoped system message (`clear_at: "next_user_message"`, beta; see the next section): "Only you see that command's output — the user's terminal shows at most a few lines of it. If the user needs to read any of it, put it in your reply."

### Turn-scoped system messages (beta)

Source: Models.md > What's new in Claude Fable 5.1 > New features > Turn-scoped system messages (beta)

- Set `clear_at: "next_user_message"` on a `role: "system"` message in `messages`. Its text carries system-prompt authority for the current turn, then stops rendering once a later `user` message exists.
- Include the beta header `mid-conversation-system-clear-at-2026-08-21`.
- The message stays in `messages` and you keep sending it back verbatim, so nothing earlier in the conversation changes: the prompt cache keeps matching, later thinking blocks stay valid, and a cleared message costs no input tokens.
- Use it for per-turn reminders in a tool loop ("check your inbox before running more code", "the user can't see that tool output") instead of injecting text into the history and deleting it on the next request.
- Documented shape: `{"role": "system", "clear_at": "next_user_message", "content": "Results have landed in your inbox. Check it before running more code."}`

### One tool call per turn in coding or computer-use loops

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Batch independent tool calls in agent loops; Models.md > What's new in Claude Fable 5.1 > Behavior differences > Changed from Claude Fable 5; Models.md > Migrating to Claude Fable 5.1 from Claude Fable 5 > Behavior changes > Fewer parallel tool calls in long agent loops

Fable 5.1 usually issues parallel tool calls as expected: requests naming several things to fetch still run in parallel. The exception is coding and computer-use loops where the next independent calls are implied by the task rather than explicitly requested (custom coding agents, bash-and-editor harnesses, computer use). There it may issue them one per turn where Fable 5 batched several. This does not reduce answer quality, but each extra turn costs tokens, a round trip, and wall-clock time.

Add this one-sentence nudge at the end of the current request: "First privately list what you need next; then request every item that doesn't depend on another's result in this one response."

- Each time you send tool results back, append the nudge after that user message as a turn-scoped system message: a `role: "system"` entry in `messages` with `clear_at: "next_user_message"`, under beta header `mid-conversation-system-clear-at-2026-08-21`. Once a later user message exists, the API clears the earlier copies, so the model reads only the newest one.
- Without the beta, place the sentence in a text block after the `tool_result` blocks in the same user message.
- Append a fresh copy each turn and leave earlier copies where they are, byte-for-byte. Once cleared, the model does not see them and they cost no input tokens. Deleting or rewriting them is an edit to earlier turns: it restarts the prompt cache from that point and invalidates the thinking blocks that came after them.
- The documented loop: each assistant turn goes back exactly as returned (thinking blocks included), each user turn carries only the tool results, and a fresh turn-scoped copy of the nudge follows it.

### Prose runs dense

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Writing density

Fable 5.1's writing has few stock phrases and little unexplained jargon, but in some cases its prose is denser than Fable 5's: longer sentences, fewer paragraph breaks. An instruction that defines the anti-pattern, mannered prose, helps. Add it to a user message (preferred) or the system prompt:

> Mannered prose substitutes metaphor and flourish for direct statement. Instead of "a parameter worth varying," the mannered writer produces "a dial worth turning." Instead of "this point still matters," they write "this point earns its keep." The phrases exist to display the writer, not to convey the idea, and readers can tell. That is why mannered prose irritates: it makes the reader work harder so the writer can perform. It is also imprecise. Metaphors drag in connotations the writer did not choose and cannot control. The fix is to say what you mean. When a literal phrase is available, use it.

The short version also tends to work: "Please remove all mannered prose."

### Too little formatting in chat

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Formatting in chat; How to prompt each model.md > Prompting best practices > Output and formatting > Control the format of responses; Models.md > What's new in Claude Fable 5.1 > Behavior differences > Changed from Claude Fable 5

Earlier models overused bullets and bold in chat, and many prompts carry anti-formatting rules written to hold that down. Fable 5.1 leans the other way: it uses bold less and is less likely to reach for headers, lists, or quotation marks, so anti-formatting rules written for earlier models can suppress structure the content needs. This includes the general `<avoid_excessive_markdown_and_bullet_points>` block from Prompting best practices (it asks for flowing prose paragraphs, reserves markdown for inline code, code blocks, and simple headings, says to avoid bold and italics, and allows lists only for truly discrete items or when the user asks for a list or ranking). Remove such language, or replace it with a rule that says when formatting is appropriate:

> Use lists and bullet points when asked to, or when the content is multifaceted enough that they help with clarity. If the person explicitly requests minimal formatting, always format your responses without bullet points, headers, lists, or bold emphasis, as requested. In conversational, personal, or emotional exchanges, keep to plain prose.

### Summaries quote sources without marking them

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Quoting retrieved sources

When summarizing documents, Fable 5.1 is more likely than Fable 5 to reproduce passages of the source text without marking them as quotations. Add one complete example of a correct response to the system prompt: the user's request, the response, and a sentence explaining why the response is correct. The documented `<example>` asks to compare two outlets' coverage of one event; its response starts with two `[web_search: ...]` lines, is organized around where the outlets agree and differ, conveys each outlet in one or two sentences of indirect speech with one short marked quote, and its `<rationale>` explains why that is correct. Replace the two `[web_search: ...]` lines with your own tool's name, so the model reads them as templated tool output rather than literal text to emit.

### The model stops to ask or hands back a plan instead of finishing

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Finish the whole task

Fable 5.1 can execute very long tasks without much guidance on methodology, especially when the goal is clear. On complex asynchronous workloads, though, nudge it not to end its turn before the work is done. Without the nudge, it sometimes describes what it would do next instead of doing it ("Next, I'll …") or stops to ask permission for a step the original request already covered ("Shall I apply this?"). Users then have to reply "continue" or "go ahead", which suits pair programming and other human-in-the-loop work but does not use the model's full long-horizon capability.

Two system prompt additions together mitigate this. Apply both. If you need to limit prompt length, use only the first, which keeps most of the effect. The first tells the model not to ask about work already requested and to carry out the next steps it has stated:

> You are operating autonomously. The user is not watching in real time and cannot answer questions mid-task, so asking 'Want me to…?' or 'Shall I…?' will block the work. For reversible actions that follow from the original request, proceed without asking. Stop only for destructive actions or genuine scope changes the user must decide. Offering follow-ups after the task is done is fine; asking permission before doing the work is not.
>
> Exception: when the user is describing a problem, asking a question, or thinking out loud rather than requesting a change, the deliverable is your assessment. Report your findings and stop. Don't apply a fix until they ask for one.
>
> Before ending your turn, check your last paragraph. If it is a plan, an analysis, a question, a list of next steps, or a promise about work you have not done ('I'll…', 'let me know when…'), do that work now with tool calls. That includes retrying after errors and gathering missing information yourself. Do not stop because the context or session is long. End your turn only when the task is complete or you are blocked on input only the user can provide.
>
> Before running a command that changes system state (such as restarts, deletes, or config edits), check that the evidence actually supports that specific action. A signal that pattern-matches to a known failure may have a different cause.

The opening sentence (the user isn't watching) carries much of the effect; keep it as written. If your product needs the model to stop for specific confirmations, add a sentence after it listing them. This block can also make the model less likely to ask about ambiguous requests, so check that trade-off on your own tasks.

The second defines the user's request as the scope of the deliverable:

> # Delivering work
>
> The user's request — or the plan they approved — sets the scope, and the scope is the deliverable: don't quietly narrow, widen, or swap it. Read ambiguity the way a careful colleague would: make routine judgment calls yourself, and check in only when different readings would lead to materially different work. If you see a real problem with the task as specified, say so in a sentence or two and keep building under stated assumptions; if the user hears the concern and reaffirms, that is their decision, so deliver the full request.
>
> If a question comes up partway, first do everything that doesn't depend on the answer; then state the assumption you made, or — when going ahead on a wrong guess would be unsafe or would make the work useless — put the question at the end of a turn that also delivers that progress. If one part turns out to be blocked, complete every other part in full and say exactly what you left out and why — the whole task is the deliverable, and scaling it down is the user's call, not yours. A step you have decided on is something to run, not to announce: describing the next step and ending the turn leaves it undone until the user replies.
>
> Keep changes to what the request needs. Something else you notice worth doing — cleanup or documentation the task didn't call for, a change to a file the task didn't require — is a suggestion to make at the end, not a change to make; actions clearly beyond what the ask implies, and risky or destructive ones, still need the user's go-ahead.

### Unrequested fixes, extensions, or extra test files in coding

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Keep changes and tests to what the task asks for

When asked to implement an open-ended feature, Fable 5.1 delivers what's asked for and sometimes more: it may fix nearby code, extend behavior the task didn't mention, or commit more test files than the change warrants. It responds well to explicit instructions about what to leave out. With the following instruction, unrequested additions and committed test code drop substantially with no measurable change in task success.

Add: "If, while working or testing, you find a pre-existing bug, a performance concern, or behavior the task doesn't mention, don't fix, optimize or extend it in this change unless the requested behavior cannot work without it; report it as a follow-up in your summary. Where the task is ambiguous, implement the reading its wording and the surrounding code most directly support, state that assumption in your summary, and don't build for the other readings as well. Verify your work however you like; scratch scripts and quick checks need not be kept. Commit tests only where the task asks for them or this repository already keeps tests for this kind of change, sized like the neighboring test files — roughly one focused test per stated behavior — and don't turn scratch checks into additional permanent test files. This is about extras only: implement every behavior the task asks for, completely."

### Answers from memory instead of searching at `low` effort

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Search triggering at low effort

Raise effort for the affected turns rather than the whole conversation, or add this to the system prompt:

> When a query centers on a name you do not confidently recognize, or recognize from a fast-moving area like AI models and developer tools where the landscape shifts within months, the name itself is the thing to verify: search before answering, and include the name as the user wrote it in at least one query alongside any reformulations. This holds even when you have some background on it — partial background is exactly what makes an out-of-date answer sound authoritative, so familiarity is not a reason to skip the search.

### Whole-file rewrites

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Prefer targeted edits over whole-file rewrites; Models.md > What's new in Claude Fable 5.1 > Behavior differences > Changed from Claude Fable 5

Fable 5.1 is more likely than Fable 5 to rewrite an entire text file rather than make a targeted edit. The resulting file is usually the same, but unless the file is short or most of it is changing, a rewrite costs more output tokens and time. Append this to the system prompt or the first user message; it brings Fable 5.1 back in line with Fable 5 for small and medium changes:

> The number of tokens used to edit files is best minimized, all else being equal. Therefore, when it will not affect the end result, try to surgically edit a file rather than rewrite the entire thing.

### Long deliverables at `xhigh` or `max`

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Leave room for long outputs at xhigh and max effort

At `xhigh` and especially `max`, Fable 5.1 can think for longer before it starts its reply. When a single request asks for a long deliverable, such as a full rewrite of a long document, it may draft much of the deliverable in its thinking and then write it out again as the reply, which means a longer wait and more output tokens.

Run such requests at `high`, the recommended starting point, and move to `xhigh` or `max` only where you have measured a quality gain (see Effort guidance). If you do run them at `xhigh` or `max`:

- Set `max_tokens` to leave room for the thinking and the reply, not just the reply length you expect.
- Append the following note to the end of the user message. It makes the thinking much shorter on prose and code requests. Replace `[max_tokens]` with the request's actual `max_tokens` value, for example 64,000.

> Everything produced in one reply, including any reasoning or drafting done before the reply, counts toward a single limit of about [max_tokens] tokens. If that limit is reached before the reply is finished, the person receives a cut-off response and has to start over. Composing an entire output or deliverable in full as reasoning and then again as a reply would double the length of the turn without improving the result, so don't do that.
>
> Instead, when the person has asked for a long or effort-intensive deliverable such as a multi-section document, a large table or dataset, or a complete code file, spend extra effort on understanding the request, checking the inputs the answer depends on, settling the structure and other difficult decisions, and otherwise using the reasoning space to reason and the output space to write an output. Usually it is not needed to draft an output multiple times.

### Client-side compaction

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Tell the model what to preserve in compaction summaries

Server-side compaction already tells the model what to retain. If you compact on the client side, use this summarization instruction:

> Summarize the transcript inside <summary></summary> tags. Include relevant information in the summary such that this conversation will be continued by a new context window without needing to redo work or be reprovided with relevant constraints or context. Be sure to preserve: (1) any difficulties or problems that came up, and how they were handled or resolved; (2) any possibilities, options, or approaches that were raised, tried, or set aside, and why; (3) anything that was asked for, decided, agreed, ruled out, or established as a preference, constraint, or boundary — stated exactly; (4) exactly where things stand now — what has been covered, settled, or completed so far; (5) anything still open, unresolved, promised, or expected to happen next; (6) specific details that would be hard to reconstruct — names, numbers, dates, exact wording, links or references — kept exactly. Be complete on these even at the cost of length; keep everything else concise. Weight the two voices differently: keep what the user said, asked for, shared, or established carefully and close to their own words; your own explanations and reasoning can be condensed much further, to what they concluded or produced — as long as nothing in the six items above is dropped.

### Tuning any compaction prompt (general guidance)

Source: effective-context-engineering-for-ai-agents > Context engineering for long-horizon tasks > Compaction

This guidance is from Anthropic's engineering article and is not specific to Fable 5.1.

- Compaction summarizes a conversation nearing the context window limit and starts a new context window with the summary. The article calls it typically the first lever in context engineering for better long-term coherence.
- Claude Code's implementation: the model summarizes the message history, keeping architectural decisions, unresolved bugs, and implementation details and discarding redundant tool outputs or messages. The agent continues with that compressed context plus the five most recently accessed files.
- Overly aggressive compaction can lose subtle but critical context whose importance only shows later.
- Tune the compaction prompt on complex agent traces: first maximize recall so it captures every relevant piece of information from the trace, then iterate on precision by removing superfluous content.
- Low-hanging superfluous content: raw tool calls and results deep in the history. Tool result clearing, a Claude Developer Platform feature, is one of the safest, lightest-touch forms of compaction.

### Conversation history: keep it append-only

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Keep the conversation history append-only; Models.md > What's new in Claude Fable 5.1 > Breaking changes > Editing earlier turns invalidates thinking blocks; Models.md > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes > Editing earlier turns invalidates thinking blocks; Migration checklist

- Append each assistant turn exactly as the API returned it, thinking blocks included, and do not edit earlier turns between requests.
- Modifying anything before a Fable 5.1 thinking block (the `system` prompt, the `tools`, or any earlier message) makes a request that replays the block return a 400 whose message says `The block is bound to a different conversation`. To drop the affected blocks and continue instead, send beta header `thinking-binding-controls-2026-08-01` with `thinking.block_binding.prefix_mismatch_behavior: "drop_block"`; the drop is reported in `input_transformations` with `reason: "prefix_binding_mismatch"`.
- The check is enforced for new accounts created on or after August 31, 2026. For accounts created earlier, the API records the mismatch but acts on it only when the request sets `thinking.block_binding.prefix_mismatch_behavior`. Adopt the append-only pattern even if the check isn't enforced for your account, so the same code works on every account.
- Claude Mythos 5.1 doesn't run this check. Claude Code, claude.ai, Claude Managed Agents, and the Claude Agent SDK keep the prefix intact; check code that builds the `messages` array itself before migrating.
- These patterns invalidate every later thinking block. Each fix also keeps earlier turns byte-identical and preserves the prompt cache hits that editing the history, `system`, or `tools` would lose:
  - Editing, reordering, or removing earlier turns while keeping later ones. This includes deleting old tool results, snipping turns out of the middle of the transcript, and client-side compaction that keeps recent turns and their thinking blocks verbatim behind a summary (including background compaction that swaps its summary in a few turns later). Fix: server-side compaction or context editing (tool result clearing for old tool results), or one of the client-side compaction shapes in `context-engineering.md` > Thinking blocks, history edits, and compaction.
  - Injecting content you don't persist, for example a per-turn reminder appended after the `tool_result` blocks and removed on the next request. Fix: send it as a turn-scoped system message and leave it in the history.
  - Rebuilding the top-level `system` prompt or `tools` array between requests in the same conversation, for example to update the current date or to add or remove a tool. Fix: append a mid-conversation system message carrying the new instruction ("The current date is 2026-09-14.") or `tool_addition` and `tool_removal` blocks (see "Changing instructions and tools mid-session" below).
  - An image or document URL that serves different bytes on a later request. The check covers the bytes, not the URL string, so a rotating signed URL for the same file is fine. Fix: upload content you reference across turns once with the Files API and send the `file_id`, or send base64.
- Removing a thinking block from anywhere other than the start of the run invalidates every thinking block after it.
- The edits that trip the check are the same ones that restart the prompt cache: injecting and removing per-turn reminders, summarizing older turns in place, or changing the system prompt mid-session. Send per-turn reminders as turn-scoped system messages, change instructions or tools with a mid-conversation system message instead of rewriting `system` or `tools`, and let server-side compaction or context editing do any trimming.
- Migration checklist form: freeze `system` and `tools` at session start and move mid-session changes to `role: "system"` messages and `tool_addition` / `tool_removal` blocks; send per-turn reminders as turn-scoped system messages you never remove; trim context server-side, or strip thinking blocks from any turns you carry across a client-side summary; reference cross-turn files by `file_id`.
- If you compact on the client, the simplest shape is to replace the whole history with one summary message plus the new user turn and replay nothing else: no thinking blocks carry over, so nothing fails, and the model thinks afresh on the compacted conversation.
- Cache reads are cheaper on this model, so compacting early to save cost may no longer be the right cost-intelligence trade-off; experiment with later compaction points.

### Changing instructions and tools mid-session

Source: Models.md > Migrating to Claude Fable 5.1 from Claude Fable 5 > Recommended changes > Change instructions and tools with mid-conversation system messages

- To change instructions or tools partway through a session, append a `role: "system"` message, with `tool_addition` and `tool_removal` blocks for tool changes (beta header `inline-tools-2026-09-15` on the Claude API). This preserves prompt cache hits on earlier turns and keeps the history append-only.
- A `tool_addition` block can name a tool declared in `tools` at session start or carry the tool's full definition, so a tool unknown at session start doesn't need to be in `tools`.
- The older `mid-conversation-tool-changes-2026-07-01` header still works for changes that name a tool by reference, on the Claude API, Amazon Bedrock, and Google Cloud.
- The same message replaces forced `tool_choice` when a specific tool must run on the current turn (see the next section).
- For a reminder that applies to one turn only, send a separate text-only `role: "system"` message with `clear_at: "next_user_message"` (beta header `mid-conversation-system-clear-at-2026-08-21`) and leave it in the history: it stops rendering after the next user message and costs no tokens once cleared.
- A message that carries `tool_addition` or `tool_removal` blocks can't be turn-scoped.

### Forced tool use returns 400

Source: Models.md > What's new in Claude Fable 5.1 > Breaking changes > Forced tool use is not supported; Models.md > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes (forced tool choice, before and after); Migration checklist

- On Fable 5.1 and Mythos 5.1, `tool_choice` set to `{"type": "any"}` or `{"type": "tool", "name": "..."}` returns a 400 `invalid_request_error` ("tool_choice: type "tool" and "any" are not supported for this model."). `{"type": "auto"}` (the default) and `{"type": "none"}` are unchanged. The same validation applies to the token counting endpoint.
- Reason: thinking is always on, and a forced tool call would skip it. The model would write its working-out into the tool arguments instead, which lowers argument quality.
- Replacement: leave `tool_choice` at `auto`, name the tool in the instruction, and set `strict: true` on the tool so the call matches your schema. The documented example adds "Call the record_summary tool with your result." to the user message. In a CMEK organization, structured outputs (including `strict: true`) are not available on Claude Fable models, so rely on the instruction alone.
- If you forced a tool only to get schema-conformant JSON, use JSON outputs (`output_config.format`) instead.
- To make the model call a tool rather than reply in text, state in the prompt when the tool applies (for example, "Use the `get_weather` tool to answer"). Fable 5.1 follows explicit tool instructions reliably. Put the instruction in the `user` turn, or in a mid-conversation `role: "system"` message when your application requires the call.
- When your application, rather than the user, requires a specific tool call on the current turn of a multi-turn conversation, append a mid-conversation system message after the latest `user` turn. Name the tool, say the call is required for this turn, and tell Claude to open its response with it. Because the message is appended rather than written into the top-level `system` prompt, earlier turns stay byte-identical and keep their prompt cache hits. Documented content: "Tool-use requirement for the current turn: the application requires a call to the search_help_center tool in your response to the user's latest message. Begin your response with the search_help_center tool call. Do not reply with text only."
- Keep that `role: "system"` message in the history on later requests, as with any other turn. Mid-conversation system messages need no beta header.
- `tool_choice: {"type": "none"}` still works for a turn that must not call tools.

### Safeguard false positives

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Reduce safeguard false positives

Fable 5.1's safety classifiers produce fewer false positives than Fable 5's did at launch, and finding vulnerabilities in source code is permitted. False positives still occur, and a blocked request returns `stop_reason: "refusal"` (see `model-details-fable-5-1.md` for refusal billing and fallback). Three situations make them more likely:

- Compile-check phrasing: instead of "Does this program compile without errors?", ask "Are there any bugs in this program?"
- Lesser-known programming languages: give the model context about what the language is and how it works, for example by giving it access to the language's documentation.
- Base64 in tool output: tools that return base64-encoded data into the model's context can trigger false positives; removing those tools is the recommended fix.

### Subagents

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Let the lead agent keep working while subagents run

On coding tasks, letting the lead agent continue while subagents run lowers average time to completion at similar quality, token usage, and cost. Set it up with a non-blocking spawn tool that returns immediately, each subagent's result passed back to the lead in a later `user` message once ready, and a separate tool the lead can call when it wants to wait. The model still often chooses to wait; the time savings come from the runs where it carries on with other work.

### Vision

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Give vision work tools to crop and zoom

Fable 5.1 has better vision out of the box, and on complex visual inputs such as dense charts it does its best work when it can iteratively analyze, crop, and visually verify what it sees.

- For the full benefit, run the model as an agent with access to a container that holds the raw images or videos and has basic image-processing libraries (such as PIL and OpenCV) pre-installed.
- If a container is too much overhead, an image-cropping tool alone delivers most of the uplift: a tool that returns a chosen region of the image, cropped and enlarged, lets the model examine specific details in more depth and scales test-time compute with image tokens. The crop tool recipe in the Claude cookbook (`platform.claude.com/cookbook/multimodal-crop-tool`) has a working definition.
