# Prompting legacy models still in use

Compiled 2026-10-10 from the platform pages "Prompting Claude Fable 5", "Prompting Claude Opus 5", "Prompting Claude Opus 4.8", "Prompting Claude Sonnet 5", and the Opus 4.5 and Opus 4.6 notes on "Prompting best practices", the prompt engineering tutorial note on the "Prompt engineering overview" page, and "Effective context engineering for AI agents" (anthropic.com/engineering, Sep 29, 2025) (see `sources.md`). Use this file only when the user stays on one of these models; the current-model files take precedence when the user can move. The documentation compiled here gives no dedicated prompting pages for Sonnet 4.6, Opus 4.7, Opus 4.6, Opus 4.5, or Haiku 4.5. For Opus 4.5 and Opus 4.6, use the notes in section 5; for anything else about these models, say "the documentation does not cover this".

## Contents

1. Claude Fable 5 (and Mythos 5)
2. Claude Opus 5
3. Claude Opus 4.8
4. Claude Sonnet 5
5. Claude Opus 4.5 and Claude Opus 4.6
6. Carrying older prompts to more capable models

---

## 1. Claude Fable 5 (and Mythos 5)

Source: How to prompt each model.md > Prompting Claude Fable 5 (intro and Note; Capability improvements; Longer turns by default; Consider all effort levels; Strong instruction following; Ground progress claims during long runs; State the boundaries; Parallel subagents; Construct a memory system; Rare cases of early stopping; Rare cases of context-budget concern; Give the reason, not only the request; Readability when communicating with the user; Recommended scaffolding changes).

Default effort `high`; prefill and sampling parameters rejected. Thinking: adaptive thinking only, summarized-only thinking output, no extended thinking budgets. Built for problems too complex, long-running, or ambiguous for prior models, and also reliable on simple tasks. It has several behavioral differences from Claude Opus 4.8 that may require prompt or scaffolding updates; treat capability improvements at this level as a prompt to re-evaluate which instructions, tools, and guardrails are still needed.

### Safety classifiers and fallback

Source: How to prompt each model.md > Prompting Claude Fable 5 > Note; Capability improvements.

- Not intended for offensive cybersecurity or biology and life sciences work; requests in those domains can return `stop_reason: "refusal"`.
- The safety classifiers target offensive cybersecurity techniques (such as building exploits, malware, or attack tooling), biology and life sciences content (such as lab methods or molecular mechanisms), and extraction of the model's summarized thinking. Benign cybersecurity work and beneficial life sciences tasks may also trigger them.
- To re-route declined requests automatically, configure server-side or client-side fallback to Claude Opus 4.8.

### Effort and turn length

Source: How to prompt each model.md > Prompting Claude Fable 5 > Consider all effort levels; Longer turns by default.

- Effort: `high` for most tasks, `xhigh` for the most capability-sensitive, `medium` or `low` for routine work; lower settings still perform well and often exceed `xhigh` on prior models. Reduce effort if a task completes but takes longer than necessary, or if you want a quicker, more interactive working style.
- On routine work at higher effort, it can gather context and deliberate beyond what the task needs. Higher effort also often produces excellent verification behavior, sophisticated reasoning, and the most rigorous output. To prevent unrequested tidying or refactoring at higher effort: "Don't add features, refactor, or introduce abstractions beyond what the task requires. A bug fix doesn't need surrounding cleanup and a one-shot operation usually doesn't need a helper. Don't design for hypothetical future requirements: do the simplest thing that works well. Avoid premature abstraction and half-finished implementations. Don't add error handling, fallbacks, or validation for scenarios that cannot happen. Trust internal code and framework guarantees. Only validate at system boundaries (user input, external APIs). Don't use feature flags or backwards-compatibility shims when you can just change the code."
- Longer turns by default: individual requests on hard tasks can run for many minutes at higher effort, especially when the task requires gathering context, building, and self-verifying, and autonomous runs can extend for hours. Adjust client timeouts, streaming, and user-facing progress indicators before migrating, and consider restructuring harnesses to check on runs asynchronously, for example through scheduled jobs, rather than blocking.
- Anti-overplanning when a task is ambiguous: "When you have enough information to act, act. Do not re-derive facts already established in the conversation, re-litigate a decision the user has already made, or narrate options you will not pursue in user-facing messages. If you are weighing a choice, give a recommendation, not an exhaustive survey. This does not apply to thinking blocks."

### Instruction following, brevity, and checkpoints

Source: How to prompt each model.md > Prompting Claude Fable 5 > Strong instruction following.

- Strong instruction following: one brief instruction beats enumerating each behavior by name.
- When unsteered, especially at higher effort, it can elaborate beyond what the task needs: surveying options it won't pursue, explaining root causes at length, producing heavily structured PR descriptions, or writing comments that narrate what the next line does. A short brevity instruction is as effective as listing each pattern: "Lead with the outcome. Your first sentence after finishing should answer "what happened" or "what did you find": the thing the user would ask for if they said "just give me the TLDR." Supporting detail and reasoning come after. Being readable and being concise are different things, and readability matters more. The way to keep output short is to be selective about what you include (drop details that don't change what the reader would do next), not to compress the writing into fragments, abbreviations, arrow chains like A → B → fails, or jargon."
- Checkpoints in long-running workflows, without enumerating every case: "Pause for the user only when the work genuinely requires them: a destructive or irreversible action, a real scope change, or input that only they can provide. If you hit one of these, ask and end the turn, rather than ending on a promise."

### Grounding and boundaries

Source: How to prompt each model.md > Prompting Claude Fable 5 > Ground progress claims during long runs; State the boundaries; Give the reason, not only the request.

- On long autonomous runs, instruct it to audit progress against actual tool results. In Anthropic's testing, this nearly eliminated fabricated status reports even on tasks designed to elicit them: "Before reporting progress, audit each claim against a tool result from this session. Only report work you can point to evidence for; if something is not yet verified, say so explicitly. Report outcomes faithfully: if tests fail, say so with the output; if a step was skipped, say that; when something is done and verified, state it plainly without hedging."
- It can occasionally take unrequested actions (drafting an email when none was asked for, creating defensive git-branch backups). Define explicit constraints on what it should and should not do: "When the user is describing a problem, asking a question, or thinking out loud rather than requesting a change, the deliverable is your assessment. Report your findings and stop. Don't apply a fix until they ask for one. Before running a command that changes system state (restarts, deletes, config edits), check that the evidence actually supports that specific action. A signal that pattern-matches to a known failure may have a different cause."
- Give the reason, not only the request: "I'm working on [the larger task] for [who it's for]. They need [what the output enables]. With that in mind: [request]."

### Subagents and memory

Source: How to prompt each model.md > Prompting Claude Fable 5 > Parallel subagents; Construct a memory system.

- It dispatches parallel subagents more readily than prior models. Use subagents frequently, give explicit guidance about when delegation is appropriate, and prefer asynchronous communication between orchestrator and subagents over blocking until each returns. Long-lived subagents that keep their context across subtasks save time and cost through cache reads and avoid bottlenecking on the slowest subagent. Instruction: "Delegate independent subtasks to subagents and keep working while they run. Intervene if a subagent goes off track or is missing relevant context."
- Memory system: it performs particularly well when it can record lessons from previous runs and reference them. Provide a place to write notes, as simple as a Markdown file: "Store one lesson per file with a one-line summary at the top. Record corrections and confirmed approaches alike, including why they mattered. Don't save what the repo or chat history already records; update an existing note rather than creating a duplicate; delete notes that turn out to be wrong."
- To bootstrap the memory from existing history, have it review past sessions: "Reflect on the previous sessions we've had together. Use subagents to identify core themes and lessons, and store them in [X]. Make sure you know to reference [X] for future use."

### Rare early stopping and context-budget concern

Source: How to prompt each model.md > Prompting Claude Fable 5 > Rare cases of early stopping; Rare cases of context-budget concern.

- Deep into a long session it can occasionally end a turn with a text-only statement of intent ("I'll now run X") without issuing the tool call, or pause to ask permission when it already has enough to proceed. A "continue" or "go ahead and do it end to end" suffices. To define when pausing is appropriate, pair this with the checkpoint instruction above.
- For autonomous pipelines, add a system reminder: "You are operating autonomously. The user is not watching in real time and cannot answer questions mid-task, so asking "Want me to…?" or "Shall I…?" will block the work. For reversible actions that follow from the original request, proceed without asking. Offering follow-ups after the task is done is fine; asking permission after already discussing with the user before doing the work is not. Before ending your turn, check your last paragraph. If it is a plan, an analysis, a question, a list of next steps, or a promise about work you have not done ("I'll…", "let me know when…"), do that work now with tool calls. End your turn only when the task is complete or you are blocked on input only the user can provide."
- In very long sessions it can occasionally suggest a new session, offer to summarize and hand off, or trim its own work, most often when the harness shows a remaining-token countdown. Avoid surfacing explicit context-budget counts where possible. If the harness must show them, add: "You have ample context remaining. Do not stop, summarize, or suggest a new session on account of context limits. Continue the work."

### Readability

Source: How to prompt each model.md > Prompting Claude Fable 5 > Readability when communicating with the user.

In extended or agentic conversations it can produce dense arrow-chain shorthand, deep implementation detail, references to thinking the user never saw, or overly technical phrasing. Communication-style addendum: "Terse shorthand is fine between tool calls. Your final summary is different: it's for a reader who didn't see any of that. If you've been working for a while without the user watching (overnight, across many tool calls, since they last spoke), your final message is their first look at any of it. Write it as a re-grounding, not a continuation of your working thread: the outcome first, then the one or two things you need from them, each explained as if new. The vocabulary you built up while working is yours, not theirs; leave it behind unless you re-introduce it. When you write the summary at the end, drop the working shorthand. Write complete sentences. Spell out terms. Don't use arrow chains, hyphen-stacked compounds, or labels you made up earlier. When you mention files, commits, flags, or other identifiers, give each one its own plain-language clause. Open with the outcome: one sentence on what happened or what you found. Then the supporting detail. If you have to choose between short and clear, choose clear."

### Scaffolding changes

Source: How to prompt each model.md > Prompting Claude Fable 5 > Recommended scaffolding changes.

- Start at the top of your difficulty range: pick a task harder than what you'd assign to prior models, and have it scope the task, ask clarifying questions, and execute.
- Make self-verification explicit in long-run prompts; separate, fresh-context verifier subagents tend to outperform self-critique. For long-running tasks: "Establish a method for checking your own work at an interval of [X] as you build. Run this every [X interval], verifying your work with subagents against the specification."
- Refactor existing prompts and skills: skills written for prior models are often too prescriptive and can degrade output quality. Review and consider removing older instructions if default performance is better. Fable 5 also does a good job of updating skills on the fly based on what it learns from the task at hand.
- Never instruct the model to reproduce its reasoning in the response.

## 2. Claude Opus 5

Source: How to prompt each model.md > Prompting Claude Opus 5 (Capability improvements; Response length and verbosity; User-facing progress updates; Written deliverable length; Task scope and over-verification; Controlling subagent spawning; Self-correction; Running with thinking disabled); Opus 5.5 migration guide. Price $5 / $25; default effort `high`; thinking on by default and can be disabled only at `high` or below; 1M context default and maximum. Opus 5.5 is cheaper and matched Opus 5 at `high` from its default `medium`, so recommend the upgrade when the user can move.

- Multi-file coding: give the full spec up front and let it run.
- Code review: high precision and recall, and accuracy holds at lower effort, which supports a fast pass at review time and a more thorough pass later. If the review prompt says "only report high-severity issues" or "be conservative", it may follow that literally and report less; ask it to report everything and filter in a separate pass instead.
- Effort (Source: How to prompt each model.md > Prompting Claude Opus 5 > Capability improvements > Efficiency at lower effort): `low` and `medium` produce strong quality at a fraction of the tokens and latency of higher settings. Start with the default (`high`) and adjust based on your evals: use `low` and `medium` liberally as your primary control for token cost and response time wherever quality holds, and step up to `xhigh` for demanding coding and agentic work. If you carried effort defaults over from a prior model, re-run an effort sweep on your own evals.
- Responses run longer, and effort does not reliably change visible length: prompt explicitly for conciseness. For a user-facing multi-turn product: "Keep responses focused, brief, and concise. Keep disclaimers and caveats short, and spend most of the response on the main answer. When asked to explain something, give a high-level summary unless an in-depth explanation is specifically requested." In a long system prompt, add a short reminder near the end: `<tone_preference> Keep outputs reasonably concise. </tone_preference>`.
- Progress updates: it narrates readily. To tune narration down, describe the cadence: "Before your first tool call, say in one sentence what you're about to do. While working, give a brief update only when you find something important or change direction. When you finish, lead with the outcome: your first sentence should answer "what happened" or "what did you find," with supporting detail after it for readers who want it." To tune it up or change its style, describe what updates should look like and give examples; positive examples beat instructions about what not to do.
- Written deliverables (reports, Markdown documents, summaries written to disk) run longer; add: "Match the length of written documents to what the task needs: cover the substance, but do not pad with filler sections, redundant summaries, or boilerplate."
- Remove explicit verification instructions (for example "include a final verification step for any non-trivial task," "use a subagent to verify"); they cause over-verification, and removing them reduces wasted tokens with no loss in quality. The same applies to legacy harness scaffolding that adds separate verification steps. Constrain scope with: "Deliver what was asked, at the scope intended. Make routine judgment calls yourself, and check in only when different readings of the request would lead to materially different work. If the request seems mistaken or a better approach exists, say so in a sentence and continue with the task as asked rather than quietly narrowing, widening, or transforming it. Finish the whole task, and stop short of actions that are clearly beyond what was asked."
- Subagent spawning: it delegates readily. Delegation pays off on genuinely independent, sizeable tracks of work but multiplies cost and time on small tasks. Give delegation guidance, for example: "Delegate to a subagent only for large tasks that are genuinely independent and parallelizable, such as a wide multi-file investigation. Do not delegate work you can finish yourself in a handful of tool calls, and do not use subagents to verify or doublecheck your own work. If one subagent can complete the task, use one rather than several, and keep spawn counts low." Or set deterministic caps in Claude Code or the Agent SDK: `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, and the SDK's `max_budget_usd` (TypeScript: `maxBudgetUsd`). They require Claude Code 2.1.217 or later, so update a pinned SDK before pointing it at Opus 5. Claude Code adds its own delegation instruction only with the `claude_code` system prompt preset; with a custom or omitted system prompt, add a delegation instruction such as the one above yourself.
- Self-correction: avoid instructing re-checks it already performs ("double-check your answer," "re-verify before responding"); they compound with its own behavior and add cost without improving results. To limit correction narration: "Only correct an earlier statement when the error would change the user's code, conclusions, or decisions. State corrections plainly and briefly, then continue the task. For slips that change nothing for the user, make the fix and move on without noting it."
- Thinking disabled (Source: How to prompt each model.md > Prompting Claude Opus 5 > Running with thinking disabled): thinking can be disabled only at `high` or below; `thinking: {"type": "disabled"}` combined with effort `xhigh` or `max` returns a 400 error. With thinking disabled, two artifacts can occasionally appear. Tool calls as text: the model writes a tool call into its user-facing text instead of a structured `tool_use` block; the turn completes normally, the call never runs, and in agentic loops the leaked text stays in the conversation history and affects later turns. This is most common on tool-heavy workloads such as search. Internal XML tags: it can emit `<thinking>` or other internal XML tags into its visible response; remove any system-prompt rule telling the model not to think or not to reason, because that kind of instruction increases tag leakage. The primary mitigation for both is to keep thinking on and control cost with lower effort; for most tasks, thinking on at `low` effort performs better than thinking disabled at similar cost. For integrations that must keep thinking disabled, use one combined instruction: "When you use a tool, you may say a brief sentence first. If no tool can express what the user asked for, say so instead of guessing. Do not include internal or system XML tags in your response." Do not name thinking tags specifically; instructions that call them out by name are less effective than the general form.
- Asking it to write out reasoning may trigger `reasoning_extraction`.

## 3. Claude Opus 4.8

Source: Prompting Claude Opus 4.8. Same per-token price as Opus 4.7 and Opus 5; thinking off unless adaptive is set; fast mode available.

### Response length and effort

Source: How to prompt each model.md > Prompting Claude Opus 4.8 > Response length and verbosity; Calibrating effort and thinking depth.

- Response length: it calibrates length to how complex it judges the task to be, rather than defaulting to a fixed verbosity: usually shorter answers on simple lookups and much longer ones on open-ended analysis. To decrease verbosity: "Provide concise, focused responses. Skip non-essential context, and keep examples minimal." For specific kinds of verbosity (such as over-explaining), add instructions against them; positive examples showing the right level of concision tend to work better than negative examples or instructions about what not to do.
- Effort: start at `xhigh` for coding and agentic use cases, and use a minimum of `high` for most intelligence-sensitive use cases; experiment with other levels to tune token usage and intelligence. `max` can deliver performance gains in some use cases but may show diminishing returns from increased token usage and can sometimes be prone to overthinking; test it for intelligence-demanding tasks. `xhigh` is the best setting for most coding and agentic use cases. `high` balances token usage and intelligence. `medium` suits cost-sensitive use cases that reduce token usage while trading off intelligence. Reserve `low` for short, scoped tasks and latency-sensitive workloads that are not intelligence-sensitive. At `max`/`xhigh` set a large output budget (start at 64k).
- It respects effort strictly, especially at the low end. At `low` and `medium` it scopes its work to what was asked rather than going above and beyond, which is good for latency and cost; on moderately complex tasks at `low` there is some risk of under-thinking. For shallow reasoning on complex problems, raise effort to `high` or `xhigh` rather than prompting around it. If effort must stay at `low` for latency, add: "This task involves multistep reasoning. Think carefully through the problem before responding."
- Effort is likely to matter more for this model than for any prior Opus; experiment with it actively when upgrading.
- Adaptive thinking (set with `thinking: {type: "adaptive"}`) has steerable triggering. If it thinks more often than wanted, which can happen with large or complex system prompts, add guidance and measure the effect on performance: "Thinking adds latency and should only be used when it will meaningfully improve answer quality — typically for problems that require multistep reasoning. When in doubt, respond directly." For under-thinking on hard workloads at `medium`, raise effort first; for finer control, prompt for it directly.

### Tools, progress updates, instructions, tone, subagents

Source: How to prompt each model.md > Prompting Claude Opus 4.8 > Tool use triggering; User-facing progress updates; More literal instruction following; Tone and writing style; Controlling subagent spawning.

- It favors reasoning over tool calls, which gives better results in most cases. Raising effort increases tool use, especially in knowledge work; `high` or `xhigh` show substantially more tool use in agentic search and coding. Or describe when and how to use tools; if it is not using your web search tools, clearly describe why and how it should.
- It gives more regular, higher-quality progress updates through long agentic traces; remove scaffolding that forces interim status messages ("After every 3 tool calls, summarize progress"). If the length or content of updates does not fit your use case, describe what they should look like in the prompt and give examples.
- Literal instruction following, especially at lower effort: it does not silently generalize an instruction from one item to another or infer requests you didn't make. This gives precision and less thrash, and suits API use with carefully tuned prompts, structured extraction, and pipelines needing predictable behavior. To apply an instruction broadly, state the scope explicitly (for example, "Apply this formatting to every section, not just the first one").
- Tone: direct, opinionated, minimal validation-forward phrasing, sparing emoji. If the product relies on a specific voice, re-evaluate style prompts against this baseline. For a warmer or more conversational voice: "Use a warm, collaborative tone. Acknowledge the user's framing before answering."
- It spawns fewer subagents by default; this is steerable, so give explicit guidance on when subagents are desirable. Example for coding: "Do not spawn a subagent for work you can complete directly in a single response (e.g. refactoring a function you can already see). Spawn multiple subagents in the same turn when fanning out across items or reading multiple files."

### Design and frontend defaults

Source: How to prompt each model.md > Prompting Claude Opus 4.8 > Design and frontend defaults.

- Default house style: warm cream/off-white backgrounds (~`#F4F1EA`), serif display type (Georgia, Fraunces, Playfair), italic word-accents, and a terracotta/amber accent. It reads well for editorial, hospitality, and portfolio briefs but feels off for dashboards, dev tools, fintech, healthcare, or enterprise apps. It appears in slide decks and web UIs.
- The default is persistent. Generic instructions ("don't use cream," "make it clean and minimal") tend to shift it to a different fixed palette rather than producing variety. Two approaches work reliably: specify a concrete alternative (it follows explicit specs precisely: palette hex values, typography, layout, corner radius, motion), or have it propose options before building. If you relied on `temperature` for design variety, use the second approach; it produces meaningfully different directions across runs: "Before building, propose 4 distinct visual directions tailored to this brief (each as: bg hex / accent hex / typeface — one-line rationale). Ask the user to pick one, then implement only that direction."
- It needs less frontend prompting than earlier models to avoid the "AI slop" aesthetic (earlier models used a lengthier snippet from the frontend-design skill). This short snippet works with the variety advice above: "<frontend_aesthetics> NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white or dark backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character. Use unique fonts, cohesive colors and themes, and animations for effects and micro-interactions. </frontend_aesthetics>"

### Interactive coding and code review

Source: How to prompt each model.md > Prompting Claude Opus 4.8 > Interactive coding products; Code review harnesses.

- It uses more tokens in interactive, synchronous coding agents with multiple user turns than in autonomous, single-turn agents, mainly because it reasons more after user turns; this can improve long-horizon coherence, instruction following, and coding in long interactive sessions. To maximize performance and token efficiency: use `xhigh` or `high`, add autonomous features such as an auto mode, and reduce the number of human interactions required. Specify the task, intent, and relevant constraints up front in the first human turn; well-specified, clear, and accurate task descriptions up front help maximize autonomy and intelligence while minimizing extra token usage after user turns. Because Opus 4.8 is more autonomous than prior models, this usage pattern helps to maximize performance. Ambiguous or underspecified prompts conveyed over multiple user turns tend to reduce token efficiency and sometimes performance.
- Code review: higher recall and precision than prior models in internal evals, but a harness tuned for an earlier model may initially show lower recall. This is likely a harness effect, not a capability regression: with "only report high-severity issues," "be conservative," or "don't nitpick," it may investigate as thoroughly and find the bugs, then not report findings below the stated bar, especially lower-severity ones. Precision typically rises while measured recall can fall. Recommended prompt: "Report every issue you find, including ones you are uncertain about or consider low-severity. Do not filter for importance or confidence at this stage - a separate verification step will do that. Your goal here is coverage: it is better to surface a finding that later gets filtered out than to silently drop a real bug. For each finding, include your confidence level and an estimated severity so a downstream filter can rank them."
- The prompt works without a real second step, but moving confidence filtering out of the finding step often helps. If the harness has a separate verification, deduplication, or ranking stage, tell the model its job at the finding stage is coverage rather than filtering. For single-pass self-filtering, state a concrete bar instead of qualitative terms like "important", for example: "report any bugs that could cause incorrect behavior, a test failure, or a misleading result; only omit nits like pure style or naming preferences." Iterate prompts against a subset of your evals or test cases to validate recall or F1 gains.

## 4. Claude Sonnet 5

Source: Prompting Claude Sonnet 5; Sonnet 5.5 migration guide. Same prices as Sonnet 5.5 except cache reads; default effort `high`; adaptive thinking on by default, `disabled` allowed; `budget_tokens` returns 400; `temperature`, `top_p`, `top_k` return 400.

- Sonnet 5.5 recalibrates effort and replaces `disabled` with `between_tools`; its cache reads cost half. Recommend moving when the user can.

### Effort, thinking, and output budget

Source: How to prompt each model.md > Prompting Claude Sonnet 5 > Calibrating effort and thinking depth.

- Effort ladder: `max` is absolute maximum capability with no constraints on token spending; `xhigh` for the hardest coding and agentic work; `high` is the default (same as Sonnet 4.6) and balances tokens and intelligence for most use cases; `medium` for cost-sensitive use cases that trade off intelligence to reduce tokens; `low` only for short, scoped tasks and latency-sensitive workloads that are not intelligence-sensitive. Mapping: Sonnet 5 `medium` is about Sonnet 4.6 `high`; Sonnet 5 `high` is about Sonnet 4.6 `max`. It respects effort levels strictly, especially at the low end: at `low` and `medium` it scopes its work to what was asked rather than going above and beyond, which is good for latency and cost, but on moderately complex tasks at `low` there is some risk of under-thinking. For shallow reasoning on complex problems, raise effort to `high` or `xhigh` rather than prompting around it; if effort must stay at `low` for latency, add: "This task involves multistep reasoning. Think carefully through the problem before responding."
- Thinking default changed from Sonnet 4.6: requests without a `thinking` field now run with adaptive thinking (on Sonnet 4.6 the same requests ran without thinking). To turn it off, pass `thinking: {type: "disabled"}`. Because `max_tokens` caps thinking plus response text, revisit it for workloads that ran without thinking on Sonnet 4.6. If you used thinking off on Sonnet 4.6, try thinking on with lower effort on Sonnet 5.
- Adaptive thinking triggering is steerable. If it emits thinking blocks more often than wanted, which can happen with large or complex system prompts, add guidance and measure the effect on performance: "Thinking adds latency and should only be used when it will meaningfully improve answer quality, typically for problems that require multistep reasoning. When in doubt, respond directly." For under-thinking on hard workloads at `medium`, raise effort first; for finer control, prompt for it directly.
- At `high`, `xhigh`, or `max`, leave headroom in `max_tokens` for thinking and tool calls. On long tasks adaptive thinking can use a large share of the budget; with a tight budget the response can be almost entirely thinking followed by a truncated answer and `stop_reason: "max_tokens"`. Raise `max_tokens` or drop to `medium` effort. The new tokenizer yields about 30% more tokens for the same text, so `max_tokens` limits tuned for Sonnet 4.6 may truncate equivalent output; the exact increase depends on content and workload shape.

### Length, tools, progress updates, instructions, tone

Source: How to prompt each model.md > Prompting Claude Sonnet 5 > Response length and verbosity; Tool use triggering; User-facing progress updates; More literal instruction following; Tone and writing style.

- Response length is calibrated to task complexity: shorter on simple lookups, longer on open-ended analysis. To decrease verbosity: "Provide concise, focused responses. Skip non-essential context, and keep examples minimal." Add instructions against specific kinds of verbosity (such as over-explaining); positive examples of the right concision tend to work better than negative examples or instructions about what not to do.
- More agentic than Sonnet 4.6: it reaches for tools and runs self-verification loops more readily. With thinking disabled it is less likely to reach for tools or consider searching; if you rely on tool calls with thinking off, add an explicit nudge in the system prompt. `high` or `xhigh` show substantially more tool use in agentic search and coding. Or describe when and how to use tools; if it is not using your web search tools, clearly describe why and how it should.
- It gives regular, higher-quality progress updates through long agentic traces; remove scaffolding that forces interim status messages ("After every 3 tool calls, summarize progress"). If the length or content of updates does not fit your use case, describe what they should look like in the prompt and give examples.
- Literal instruction following, especially at lower effort: it does not silently generalize an instruction from one item to another or infer requests you didn't make. This gives precision and suits API use with carefully tuned prompts, structured extraction, and pipelines needing predictable behavior. To apply an instruction broadly, state the scope explicitly (for example, "Apply this formatting to every section, not just the first one").
- Tone: prose style on long-form writing may shift; if the product relies on a specific voice, re-evaluate style prompts against the new baseline. For a warmer or more conversational voice: "Use a warm, collaborative tone. Acknowledge the user's framing before answering." If you relied on `temperature` for stylistic variety, remove `temperature`, `top_p`, and `top_k` when migrating (non-default values return 400, new for Sonnet-class models) and guide tone and variety with system-prompt instructions.

### Design, interactive coding, code review, computer use

Source: How to prompt each model.md > Prompting Claude Sonnet 5 > Design and frontend defaults; Interactive coding products; Code review harnesses.

- It may settle into a consistent default visual style on open-ended frontend and design briefs; a house style can read well for some briefs but feel off for dashboards, dev tools, fintech, healthcare, or enterprise apps. Generic instructions ("don't use that color," "make it clean and minimal") tend to shift it to a different fixed palette rather than producing variety. Either specify a concrete alternative (it follows explicit specs precisely), or have it propose options before building. Because `temperature` is not accepted, proposing options is the recommended way to get meaningfully different directions across runs: "Before building, propose 4 distinct visual directions tailored to this brief (each as: bg hex / accent hex / typeface, plus a one-line rationale). Ask the user to pick one, then implement only that direction." To steer away from the "AI slop" aesthetic, add the same short `<frontend_aesthetics>` snippet as on Opus 4.8 (no Inter, Roboto, Arial, or system fonts; no purple gradients on white or dark backgrounds; no predictable layouts or cookie-cutter design; use unique fonts, cohesive colors and themes, and animations for effects and micro-interactions).
- Interactive coding products: token usage and behavior differ between autonomous single-turn agents and interactive multi-turn agents. Use `xhigh` or `high`, add autonomous features such as an auto mode, and reduce the number of human interactions required. Specify the task, intent, and relevant constraints up front in the first human turn; ambiguous or underspecified prompts conveyed over multiple user turns tend to reduce token efficiency and sometimes performance.
- Code review harnesses: a harness tuned for an earlier model may initially show lower recall on Sonnet 5. This is likely a harness effect, not a capability regression. With "only report high-severity issues," "be conservative," or "don't nitpick," Sonnet 5 may follow the instruction more faithfully than earlier models: it may investigate just as thoroughly and identify the bugs, then not report findings it judges below the stated bar, especially lower-severity bugs. Precision typically rises, but measured recall can fall even though its underlying bug-finding ability has improved. Recommended prompt: "Report every issue you find, including ones you are uncertain about or consider low-severity. Do not filter for importance or confidence at this stage - a separate verification step will do that. Your goal here is coverage: it is better to surface a finding that later gets filtered out than to silently drop a real bug. For each finding, include your confidence level and an estimated severity so a downstream filter can rank them."
- The prompt works without an actual second step, but moving confidence filtering out of the finding step often helps. If the harness has a separate verification, deduplication, or ranking stage, tell the model explicitly that its job at the finding stage is coverage rather than filtering. For single-pass self-filtering, state a concrete bar instead of qualitative terms like "important", for example: "report any bugs that could cause incorrect behavior, a test failure, or a misleading result; only omit nits like pure style or naming preferences." Iterate prompts against a subset of your evals or test cases to validate recall or F1 score gains.
- Computer use resolutions.

## 5. Claude Opus 4.5 and Claude Opus 4.6

Source: How to prompt each model.md > Prompting best practices > Thinking and reasoning (Note); Agentic systems > Overeagerness; Capability-specific tips > Improved vision capabilities; Capability-specific tips > Frontend design; Models.md > Migrating to Claude Opus 5.5 from Claude Opus 4.6 and earlier Opus models > Behavior changes.

### Progress-update scaffolding when migrating to Opus 5.5

Source: Models.md > Migrating to Claude Opus 5.5 from Claude Opus 4.6 and earlier Opus models > Behavior changes (Built-in progress updates in agentic traces).

Since Claude Opus 4.7, the model gives more regular, higher-quality updates to the user throughout long agentic traces. When moving code from Opus 4.6 or earlier to Opus 5.5, try removing scaffolding that forces interim status messages ("After every 3 tool calls, summarize progress"). On Opus 5.5 these updates arrive in `thinking` blocks, which are empty at the default `thinking.display`; to receive them, follow the migration guide section "Text between tool calls is returned in thinking blocks", and to shape their length and contents, see "User-facing progress updates" in `prompting-opus-5-5.md`.

### The word "think" with extended thinking off (Opus 4.5)

Source: How to prompt each model.md > Prompting best practices > Thinking and reasoning (Note).

When extended thinking is disabled, Claude Opus 4.5 is particularly sensitive to the word "think" and its variants. Consider alternatives such as "consider," "evaluate," or "reason through" in those cases.

### Overengineering (Opus 4.5 and Opus 4.6)

Source: How to prompt each model.md > Prompting best practices > Agentic systems > Overeagerness.

Both tend to overengineer by creating extra files, adding unnecessary abstractions, or building in flexibility that wasn't requested. If you see this, add specific guidance to keep solutions minimal:

```text
Avoid over-engineering. Only make changes that are directly requested or clearly necessary. Keep solutions simple and focused:

- Scope: Don't add features, refactor code, or make "improvements" beyond what was asked. A bug fix doesn't need surrounding code cleaned up. A simple feature doesn't need extra configurability.
- Documentation: Don't add docstrings, comments, or type annotations to code you didn't change. Only add comments where the logic isn't self-evident.
- Defensive coding: Don't add error handling, fallbacks, or validation for scenarios that can't happen. Trust internal code and framework guarantees. Only validate at system boundaries (user input, external APIs).
- Abstractions: Don't create helpers, utilities, or abstractions for one-time operations. Don't design for hypothetical future requirements. The right amount of complexity is the minimum needed for the current task.
```

### Vision (Opus 4.5 and Opus 4.6)

Source: How to prompt each model.md > Prompting best practices > Capability-specific tips > Improved vision capabilities.

Both have improved vision compared with previous Claude models. They perform better on image processing and data extraction, particularly when multiple images are in context. The improvements carry over to computer use, where they interpret screenshots and UI elements more reliably. You can also use them to analyze videos by breaking the video into frames. To further boost performance, give Claude a crop tool or an agent skill: testing has shown consistent uplift on image evaluations when Claude can "zoom" in on relevant regions of an image. Anthropic publishes a crop tool recipe in the Claude cookbook. For more on the crop tool, see `prompting-general.md`.

### Frontend design (Opus 4.5 and Opus 4.6)

Source: How to prompt each model.md > Prompting best practices > Capability-specific tips > Frontend design.

Both build complex, real-world web applications with strong frontend design, but without guidance they can default to generic patterns that create the "AI slop" aesthetic. System prompt snippet:

```text
<frontend_aesthetics>
You tend to converge toward generic, "on distribution" outputs. In frontend design, this creates what users call the "AI slop" aesthetic. Avoid this: make creative, distinctive frontends that surprise and delight.

Focus on:
- Typography: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics.
- Color & Theme: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes. Draw from IDE themes and cultural aesthetics for inspiration.
- Motion: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions.
- Backgrounds: Create atmosphere and depth rather than defaulting to solid colors. Layer CSS gradients, use geometric patterns, or add contextual effects that match the overall aesthetic.

Avoid generic AI-generated aesthetics:
- Overused font families (Inter, Roboto, Arial, system fonts)
- Clichéd color schemes (particularly purple gradients on white backgrounds)
- Predictable layouts and component patterns
- Cookie-cutter design that lacks context-specific character

Interpret creatively and make unexpected choices that feel genuinely designed for the context. Vary between light and dark themes, different fonts, different aesthetics. You still tend to converge on common choices (Space Grotesk, for example) across generations. Avoid this: it is critical that you think outside the box!
</frontend_aesthetics>
```

## 6. Carrying older prompts to more capable models

### The interactive prompt engineering tutorial targets Claude 3

Source: How to prompt each model.md > Prompt engineering overview > Prompt engineering tutorial.

The GitHub prompting tutorial (github.com/anthropics/prompt-eng-interactive-tutorial) is an example-filled tutorial on prompt engineering fundamentals, written for Claude 3 models. Where it differs from "Prompting best practices", follow "Prompting best practices". A lighter-weight version exists as an interactive Google Sheets spreadsheet.

### Smarter models need less prescriptive engineering

Source: effective-context-engineering-for-ai-agents > Context retrieval and agentic search; Conclusion.

- The article defines agents as LLMs autonomously using tools in a loop. As the underlying models become more capable, the level of autonomy of agents can scale: smarter models let agents independently navigate nuanced problem spaces and recover from errors.
- Smarter models require less prescriptive engineering, allowing agents to operate with more autonomy. As model capabilities improve, agentic design will trend towards letting intelligent models act intelligently, with progressively less human curation. The article's advice for teams building agents on Claude: "do the simplest thing that works".
- The right level of autonomy depends on the task. A hybrid strategy (retrieve some data up front for speed, then explore autonomously) might be better suited for contexts with less dynamic content, such as legal or finance work.
- Even as capabilities scale, treat context as a precious, finite resource.
