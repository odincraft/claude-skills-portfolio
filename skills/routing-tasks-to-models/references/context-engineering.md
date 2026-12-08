# Context engineering for routed tasks

Compiled 2026-10-10 from "Effective context engineering for AI agents" (anthropic.com/engineering, Sep 29, 2025), "Effective harnesses for long-running agents" (anthropic.com/engineering, Nov 26, 2025), the platform pages "Prompting best practices" (How to prompt each model.md), "Optimizing for cost and intelligence" and the Fable 5.1 and Haiku 5.5 migration and What's new pages (Models.md), "Using Agent Skills with the API" and related skill pages (Skill best practice.md), and "The Complete Guide to Building Skills for Claude" (best practice for writing skills.md). See `sources.md`.

Contents:
- Context is a finite resource
- Tool design
- Retrieval: just-in-time and hybrid
- Long-horizon and multi-window tasks
- Harness pattern for multi-window coding agents
- Keeping the prompt cache intact across a session
- Thinking blocks, history edits, and compaction
- Elapsed-time signals on Claude Managed Agents
- Running skills through the Messages API
- Skill versions, monitoring, and distribution
- Skill runtime constraints by surface

Read this file when the rewritten prompt is for an agent or a long-running, multi-turn, or multi-window task, when the user asks how to keep context, cache, or thinking blocks healthy across a session, or when an API builder runs, versions, or distributes skills, or needs to know what a skill's runtime can reach on each surface.

## Context is a finite resource

Source: effective-context-engineering-for-ai-agents > Context engineering vs. prompt engineering; Why context engineering is important to building capable agents; The anatomy of effective context; Conclusion

- For an agent, rewrite the whole context state, not only the prompt text: system instructions, tools, Model Context Protocol (MCP), external data, and message history. An agent running in a loop keeps generating data that could matter for the next turn, so that information must be refined cyclically.
- Unlike writing a prompt, which is a discrete task, context engineering is iterative: the curation happens each time you decide what to pass to the model.
- Context rot: as the number of tokens in the context window grows, the model's ability to recall information from it drops. The article says this shows up across all models, some degrading more gently than others. It is a performance gradient, not a hard cliff: models remain highly capable at longer contexts but may show reduced precision for information retrieval and long-range reasoning compared with shorter contexts.
- Causes the article gives: the transformer lets every token attend to every other token, giving n² pairwise relationships for n tokens, and that capacity gets stretched thin as context grows; models learn attention patterns from training data where shorter sequences are more common, so they have less experience with, and fewer specialized parameters for, context-wide dependencies; and position encoding interpolation lets models handle longer sequences at the cost of some degradation in token position understanding.
- Treat context as a finite resource with diminishing marginal returns. Models have an "attention budget"; every new token draws it down, so curate the tokens the model sees.
- Guiding principle: find the smallest possible set of high-signal tokens that maximize the likelihood of the desired outcome. Keep context "informative, yet tight" across system prompts, tools, examples, and message history.
- Aim the system prompt at the minimal set of information that fully outlines the expected behavior. Minimal does not necessarily mean short: give the agent enough information up front to follow the desired behavior.
- Iterate from small: test a minimal prompt with the best model available on the task, then add clear instructions and examples only for the failure modes found in that initial testing.

## Tool design

Source: effective-context-engineering-for-ai-agents > The anatomy of effective context

- Tools should promote efficiency: return token-efficient information and encourage efficient agent behavior.
- Make each tool self-contained, robust to error, and clear about its intended use, with minimal overlap in functionality between tools. Make input parameters descriptive and unambiguous, playing to the model's strengths.
- Avoid bloated tool sets that cover too much functionality or create ambiguous decision points. "If a human engineer can't definitively say which tool should be used in a given situation, an AI agent can't be expected to do better."
- A minimal viable tool set also makes maintaining and pruning context more reliable over long interactions.

## Retrieval: just-in-time and hybrid

Source: effective-context-engineering-for-ai-agents > Context retrieval and agentic search

- Baseline today: many AI-native applications use some form of embedding-based retrieval at pre-inference time to surface context for the agent. As the field moves to more agentic approaches, teams increasingly augment these retrieval systems with just-in-time context strategies.
- Just-in-time context: instead of pre-processing all relevant data up front, keep lightweight identifiers (file paths, stored queries, web links) and load data into context at runtime with tools. Claude Code does this for data analysis over large databases: targeted queries, stored results, and Bash `head` and `tail`, so full data objects never enter context.
- Reference metadata carries signal: folder hierarchy, naming conventions, and timestamps tell the agent a file's purpose and relevance (a `test_utils.py` in a tests folder means something different from one in `src/core_logic/`).
- Progressive disclosure: letting the agent explore lets it build understanding layer by layer (file sizes suggest complexity, names hint at purpose, timestamps proxy relevance), keep only what it needs in working memory, and use note-taking for persistence.
- Trade-off: runtime exploration is slower than retrieving pre-computed data, and it needs the right tools and heuristics. Without guidance, an agent wastes context by misusing tools, chasing dead ends, or missing key information.
- Hybrid: retrieve some data up front for speed and let the agent explore the rest at its discretion. The right level of autonomy depends on the task. Claude Code loads CLAUDE.md files up front and uses glob and grep to fetch files just in time, which bypasses the issues of stale indexing and complex syntax trees. The article says the hybrid may suit less dynamic content, such as legal or finance work.
- Default advice: "do the simplest thing that works."

## Long-horizon and multi-window tasks

Source: effective-context-engineering-for-ai-agents > Context engineering for long-horizon tasks (Structured note-taking; Sub-agent architectures); How to prompt each model.md > Agentic systems > Context awareness and multiwindow workflows

- Tasks that run tens of minutes to multiple hours (large codebase migrations, comprehensive research projects) exceed the context window and need specific techniques: compaction, structured note-taking, and multi-agent architectures.
- Pick the technique by task characteristics:
  - Compaction keeps conversational flow for tasks that need extensive back-and-forth.
  - Note-taking excels for iterative development with clear milestones.
  - Multi-agent architectures handle complex research and analysis where parallel exploration pays off.
- Structured note-taking: as part of the Sonnet 4.5 launch, Anthropic released a memory tool in public beta on the Claude Developer Platform. It stores and consults information outside the context window through a file-based system, so agents can build up knowledge bases over time, maintain project state across sessions, and reference earlier work without keeping everything in context.
- Sub-agent architectures: the main (lead) agent coordinates with a high-level plan and synthesizes and analyzes results, while the detailed search context stays isolated in the subagents. The article says this pattern, from Anthropic's multi-agent research system, showed a substantial improvement over single-agent systems on complex research tasks. For the subagent brief and the condensed return, see `route-mode.md`.
- Do not wait for larger context windows as the fix: the article expects context windows of all sizes to suffer context pollution and information-relevance problems, at least where the strongest agent performance is wanted.
- When the harness compacts context or lets the model save context to external files (as Claude Code does), say so in the prompt. Otherwise the model may try to wrap up work as it nears the context limit. The documented sample prompt:

  ```text
  Your context window will be automatically compacted as it approaches its limit, allowing you to continue working indefinitely from where you left off. Therefore, do not stop tasks early due to token budget concerns. As you approach your token budget limit, save your current progress and state to memory before the context window refreshes. Always be as persistent and autonomous as possible and complete tasks fully, even if the end of your budget is approaching. Never artificially stop any task early regardless of the context remaining.
  ```

  Context awareness lets the model track its remaining context window (its "token budget") throughout a conversation, so it can execute tasks and manage context knowing how much space it has to work. The page names it for Sonnet 5, Sonnet 4.6, Sonnet 4.5 (deprecated), and Haiku 4.5, and says the memory tool pairs well with context awareness for managing context transitions.
- Give verification tools for long autonomous tasks, because the model must check correctness without continuous human feedback. For UI work: the computer use tool, the browser use tool, or a browser automation MCP server.
- Encourage complete use of context so the model finishes components before moving on. The documented sample prompt:

  ```text
  This is a very long task, so it may be beneficial to plan out your work clearly. It's encouraged to spend your entire output context working on the task - just make sure you don't run out of context with significant uncommitted work. Continue working systematically until you have completed this task.
  ```

## Harness pattern for multi-window coding agents

Source: effective-harnesses-for-long-running-agents > introduction; The long-running agent problem (and footnote 1); Environment management (Feature list; Incremental progress; Testing); Getting up to speed; Agent failure modes and solutions; Future work

The harness has two parts. An initializer agent runs the very first session with a specialized prompt that sets up the environment: an `init.sh` script, a `claude-progress.txt` file logging what agents have done, and an initial git commit showing the files added. A coding agent runs every later session, makes incremental progress, and leaves structured updates. The article calls these separate agents only because they have different initial user prompts; the system prompt, tool set, and overall harness were otherwise identical.

Compaction alone is not enough. Out of the box, even a frontier coding model (Opus 4.5) running in a loop on the Claude Agent SDK across multiple context windows, with compaction, fell short of building a production-quality web app when given only a high-level prompt such as "build a clone of claude.ai." The article's fixes are harness and prompt changes. Two failure patterns:

- Doing too much at once: the agent tried to one-shot the app, ran out of context mid-implementation, and left the next session a half-implemented, undocumented feature to guess at. This happened even with compaction, which does not always pass perfectly clear instructions to the next agent. Fix: work on one feature at a time.
- Declaring the job done too early: a later agent instance saw that progress had been made and declared the whole project finished. Fix: have the initializer agent write a structured feature list file (JSON) from the input spec, expanding on the user's prompt with end-to-end feature descriptions all initially marked failing (over 200 features in the claude.ai clone example). Have each coding agent read that file at the start of a session and choose a single feature, the highest-priority one not yet done.

End every session in a clean state: the kind of code that would be appropriate for merging to a main branch, with no major bugs, orderly and well-documented code, and nothing a developer would have to clean up before starting a new feature. End the session with a git commit (descriptive message) and a progress-file update; git also lets the model revert bad changes and recover a working state.

Session start, after the orientation steps in `prompting-general.md` (pwd, git log, progress and feature files):

- Have the initializer agent write an `init.sh` script that runs the development server, so later agents do not spend time working out how to run the app.
- At the start of each session, read `init.sh` and use it to start the development server, then run a basic end-to-end test before implementing a new feature. In the claude.ai clone example, the agent started the local development server and used the Puppeteer MCP to start a new chat, send a message, and receive a response. This catches an app left in a broken state so the agent fixes existing bugs first; implementing a new feature on top would likely make the problem worse. It also saves tokens every session, since the agent does not have to figure out how to test the code.

Testing limits observed in that harness: limitations of Claude's vision and of browser automation tools make it difficult to identify every kind of bug. For example, Claude cannot see browser-native alert modals through the Puppeteer MCP, and features relying on those modals tended to be buggier. (Observed with the article's Opus 4.5-era setup and the Puppeteer MCP specifically.)

Coverage limits the article states as open questions:

- It is unclear whether a single general-purpose coding agent performs best across contexts, or whether a multi-agent architecture with specialized agents (a testing agent, a quality assurance agent, a code cleanup agent) would do better at sub-tasks.
- The demo is optimized for full-stack web app development. Applying the lessons to other long-running agentic work, such as scientific research or financial modeling, is a stated future direction ("likely" applicable), not a demonstrated result.

## Keeping the prompt cache intact across a session

Source: Models.md > Optimizing for cost and intelligence > Cache repeated context > Why caching comes first; What breaks the cache; refs 17 and 18

- Benchmark for whether caching is engaged: over a full day of real traffic, agent loops read a median 84% of input from the cache, and the top 10% of harnesses read 94% or more. Below about 80%, look for something breaking the cache.
- Production detail (ref 17; first-party Claude API usage, 14 days ending August 23, 2026, Anthropic-internal organizations excluded): agent-loop organization-days had a median cache-read share of 84.2% of all input tokens, upper quartile 91.7%. Coding organizations supply 87% of agentic input tokens and read a median 88.5% (90.9% at 25 or more prior tool calls), upper quartile 93.4%, with about 72% of coding organization-days at 80% or more. Support, research, and data agents read 84% to 85%. The top decile of organization-days reads 95.9% or more for coding and 94.2% to 94.8% for support, research, data, and other agents. At 25 or more prior tool calls, a six-hour request-level sample of coding shows 92% read, 7% write, under 1% uncached. Unlabeled organizations, mostly small, read a median 11%. Organization-days with no tool definitions read a median 34.6%. An independent query over the same window that reconstructs conversations of 10 or more requests, instead of scoring organization-days, puts the median at 90.2%; the source says the difference is scope, not data. These are Anthropic-measured, dated, directional figures.
- Set a task budget once, on the first request: changing it partway invalidates any cached prefix that contains the budget value.
- Each context editing pass invalidates the prefix from the point it clears, and the next request pays to re-cache everything after it. Clear in a few large batches rather than many small ones.
- On Fable 5.1 and Mythos 5.1, each of these invalidations costs 50 times the read price per token, so they matter most there.
- Time cache-breaking changes (an effort switch, an added tool) for the first request after compaction, not mid-session and not the request that triggers compaction. Measured on the triage agent's long variant (Sonnet 5, 5-minute cache, August 24-25, 2026; compaction trigger 80,000 tokens): $0.81 USD per session with no changes, $0.95 USD with the changes mid-session (requests 12 and 17), $0.92 USD on the request that triggered compaction, $0.75 USD on the first request after it. Made mid-session, the effort change and the added tool rewrote 39,000 and 60,000 cached tokens; the mid-session arm paid $0.23 USD per session in cache re-writes and cost $0.20 USD more per session than the boundary (95% confidence interval $0.11 to $0.29 USD). On the triggering request, the summarization pass wrote the 81,000-token context to the cache instead of reading it: $0.21 USD against $0.04 USD one request later.
  - Do not read the boundary arm's $0.75 USD against the no-change arm's $0.81 USD as a caching saving: the boundary arm started at low effort before the change, and two no-change sessions compacted a second time near the end. The two arms' re-write costs differ by under $0.01 USD.
  - Run detail: five sessions per arm on August 24, 2026; the triggering-request arm was six sessions on August 25, 2026. The changed arms started at low effort and switched to the default effort plus one added tool. Sessions first compacted at request 21 to 25 (16 of the 21 sessions at request 22). One mid-session session ran cheap ($0.82 USD) after its model mis-called the search tool following compaction and got empty results; it is included, and without it the arm averages $0.98 USD. Accuracy averaged 14.2 of 20 labels in each August 24 arm and 14.7 in the August 25 arm. Cache reads were 91% of prompt tokens with no changes, 85% mid-session, 91% at the boundary, and 86% with the changes on the triggering request. Anthropic-internal, dated, directional.
- Make every cache-invalidating change at natural breaks, then confirm cache reads have not dropped; if they have, cache diagnostics shows where the prefix diverged.

## Thinking blocks, history edits, and compaction

Source: Models.md > Migrating to Claude Fable 5.1 from Claude Fable 5 > Breaking changes (Editing earlier turns invalidates thinking blocks) and Recommended changes (Trim context on the server); Models.md > Haiku 5.5 What's new > Behavior changes > Earlier thinking blocks stay in context

Patterns that keep earlier thinking blocks valid:

- Append-only histories: adding turns and passing earlier turns back exactly as sent and received, including appended `role: "system"` messages.
- Removing thinking blocks from earlier assistant turns, oldest first.
- Changing `effort`, `max_tokens`, or any other request parameter outside `system`, `tools`, and `messages`, and adding or moving `cache_control` markers. (This is about thinking-block validity only; an effort change can still break the prompt cache, see `model-facts.md`.)
- Server-side compaction and context editing, including thinking block clearing. They do not count as edits, because the check compares the conversation as you sent it.

Cost of dropping thinking:

- Dropping thinking blocks once, for example at a compaction boundary, has little effect. An integration that invalidates prior thinking on every request restarts the prompt cache each time, which can raise cost per task.

Compaction on Fable 5.1:

- Simplest fix: move client-side truncation or summarization to server-side compaction or context editing. Compaction's `instructions` parameter accepts your own summarization prompt.
- To keep recent turns verbatim behind a summary, or to summarize in the background while the conversation continues, use on-demand compaction (beta header `compact-2026-09-04`) instead of a client-written summary. The API writes a signed summary block that replaces the messages it summarizes; thinking blocks in the kept turns can stay valid under the documented conditions.
- If compaction stays on the client, pick one of three shapes:
  - Simple compaction (recommended): replace the whole history with one summary message plus the new user turn and replay nothing else. No thinking blocks carry over, so nothing fails. Claude models are trained on long-horizon tasks with this scheme, and it performs comparably to more elaborate ones for most workloads.
  - Keep-tail compaction: strip the `thinking` and `redacted_thinking` blocks from the kept recent turns (text and tool calls can stay), or set `prefix_mismatch_behavior: "drop_block"`. Their thinking was produced against the full history and fails behind the summary otherwise.
  - Background compaction: when the summary is built off the critical path and swapped in later, send `"drop_block"` on every request that still carries thinking produced before the swap (or strip those blocks yourself; `input_transformations` on the first response after the swap lists them), or compact synchronously.
- Never snip individual turns out of the middle of the transcript: it invalidates every later thinking block and no client-side shape avoids it. Use a mid-conversation system message for the instruction change, or server-side context editing for selective removal.

Haiku 5.5 multi-turn input:

- Haiku 5.5 keeps thinking blocks from all earlier assistant turns in context, and they count as input tokens (Haiku 4.5 kept only the latest turn's blocks). Multi-turn conversations therefore carry more input tokens than the tokenizer change alone explains. To remove older blocks, use thinking block clearing (context editing). For the `thinking.display` setting, see `model-facts.md`.

## Elapsed-time signals on Claude Managed Agents

Source: Models.md > Optimizing for cost and intelligence > Show the model elapsed time; Show the model elapsed time (How to add it)

The Claude Cookbook recipe "Multi-agent teams under latency pressure and budgets" (`github.com/anthropics/claude-cookbooks/blob/main/patterns/agents/latency_multi_agent.ipynb`) uses the same two changes described below.

The technique appends the "Time matters here" sentence to the task and an `[elapsed Ns]` clock to the newest user message before every request. Its limits on Claude Managed Agents:

- You can append the sentence to the task in the `user.message` event that starts the session, and the clock to each `user.message` and `user.custom_tool_result` event you send.
- Turns that follow the platform's built-in tools, such as web search, see the last clock you sent, not the current time.
- In a multiagent session the orchestrator writes each worker's brief, so your client cannot add the sentence to it. A worker sees a clock only in the results of custom tools you run for it.
- The measured runs used the documented wording and format, with two differences from the "count from the start of the task" guidance: their clock started at the first token of the first response, and in the measured team runs a helper's report reached the lead in a separate message after the clock, not inside the last tool result.
- Anthropic did not measure the changes on Claude Managed Agents. To show the current time before every request, and to every agent in a team, run the agent loop yourself on the Messages API.

## Running skills through the Messages API

Source: Skill best practice.md > Using Agent Skills with the API > Using Skills; Using Skills in Messages (Container parameter; Downloading generated files; Multi-turn conversations; Using multiple Skills; Error handling); Best practices > When to use multiple Skills

- Put skills in the `container` parameter: `container.skills` is a list of `{type, skill_id, version}`. `type` is `"anthropic"` (for example `xlsx`, `pptx`) or `"custom"` (for example `skill_01AbCdEfGhIjKlMnOpQrStUv`); `version` is optional and pins a version, for example `"latest"`. Up to 20 skills per request; Anthropic and custom skills can be combined in one request.
- Anthropic and custom skills compared: Anthropic skills use short IDs (`pptx`, `xlsx`, `docx`, `pdf`), date-based versions such as `20251013` or `latest`, are pre-built and maintained by Anthropic, and are available to all users. Custom skills use generated IDs (`skill_01AbCdEfGhIjKlMnOpQrStUv`), version IDs such as `skver_01AbCdEfGhIjKlMnOpQrStUv` or `latest`, are uploaded and managed through the Skills API, and are private to your workspace. The List Skills endpoint returns both sources; use its `source` parameter to filter.
- Combine skills when a task spans several document types or domains, for example data analysis (Excel) plus presentation creation (PowerPoint), report generation (Word) plus export to PDF, or custom domain logic plus document generation. Do not include unused skills; they impact performance.
- The request also needs the code execution tool: `tools: [{"type": "code_execution_20250825", "name": "code_execution"}]`.
- Files a skill creates (Excel, PowerPoint, PDF, Word) come back as `file_id` values inside `bash_code_execution_tool_result` blocks, whose `bash_code_execution_result` content lists the files. Download them with the Files API (`files.retrieve_metadata`, `files.download`); the Files API also lists and deletes files. To give a skill input files to work on, upload them with the Files API and reference them in the request with a container upload block.
- Multi-turn: the response's `container` object carries the container `id` and an `expires_at` timestamp. To reuse the container, send `container: {"id": <previous container.id>, "skills": [...]}` on later requests together with the skills list, and carry the assistant's text forward in `messages`; `container.id` carries the execution state.
- A failing skill request returns HTTP 400 with an error message that names the skill problem; handle it as a bad-request error.

## Skill versions, monitoring, and distribution

Source: Skill best practice.md > Best practices > Version management strategy; Skills for enterprise > Distribution and version control > Versioning strategy; Skill lifecycle management > Monitor; best practice for writing skills.md > Chapter 4 Distribution and sharing > Current distribution model (January 2026)

- If you omit `version` or set it to `"latest"`, requests use the newest version of the skill, so a new version uploaded by anyone in the workspace immediately changes what production agents run.
- In production, pin each skill to a specific version. The version ID comes from the create-version response or the List Skill Versions API; it is always a string, so quote it in JSON or YAML even when it looks numeric. Run the full evaluation suite before promoting a new version, and treat every update as a new deployment that needs full security review.
- In development and testing, use latest versions to validate changes before promoting them to production.
- Keep the previous version as a rollback. If a new version fails evaluations in production, revert to the last known-good version immediately.
- The Skills API has no usage analytics. Log at the application level which skills each request includes.
- API capabilities: the `/v1/skills` endpoint lists and manages skills, `container.skills` adds them to Messages API requests, the Claude Console handles version control and management, and skills work with the Claude Agent SDK for building custom agents. Skills in the API require the code execution tool beta.
- Individual users install a skill by downloading the skill folder, zipping it if needed, and uploading it to Claude.ai under Settings > Capabilities > Skills, or by placing it in the Claude Code skills directory.
- Pick the surface by use case: Claude.ai or Claude Code for end users working with skills directly, manual testing and iteration during development, and individual ad-hoc workflows; the API for applications using skills programmatically, production deployments at scale, and automated pipelines and agent systems.

## Skill runtime constraints by surface

Source: Skill best practice.md > Limitations and constraints > Runtime environment constraints; Package dependencies; Limits and constraints > Environment constraints

- claude.ai: network access varies with user and admin settings; skills may have full, partial, or no network access. Skills there can install packages from npm and PyPI and pull from GitHub repositories.
- Claude API: no network access, so skills cannot make external API calls or reach the internet. No runtime package installation; only pre-installed packages are available, listed in the code execution tool documentation. A fresh container is created unless you specify an existing container ID.
- Claude Code: full network access, the same as any other program on the user's computer. Install packages only locally, not globally, to avoid interfering with the user's computer.
- List the packages a skill needs in its SKILL.md and check that they are available in the code execution tool documentation. Plan skills to work within these constraints.
