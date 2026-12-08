# Routing and effort

Compiled 2026-10-10 from the platform pages "Choosing the right model", "Optimizing for cost and intelligence", "Models overview", and the per-model prompting pages (see `sources.md`). Model facts cited here live in `model-facts.md`; this file holds the decision rules. Where the documentation is silent, the rule is to say so, not to fill the gap.

## Contents

1. The documented default rule
2. Selection matrix
3. Two starting strategies
4. Effort: defaults and what it governs
5. Effort by model
6. Start-here decisions when the user already runs a model
7. Signals the docs attach to task types
8. Cost levers in the documented order
9. Multi-model strategies and when they pay
10. What the documentation does not cover

---

## 1. The documented default rule

Source: Models overview > Compare models; Optimizing > Compare models on cost per task; Choosing > Model selection matrix.

"If you're unsure which model to use, start with Claude Opus 5.5 for most workloads. Use Claude Fable 5.1 for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at higher effort still fall short." The cost page restates it: "For most agent workloads, start with Claude Opus 5.5 at its default effort (medium), and use Claude Fable 5.1 for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at higher effort still fall short." Two more rules sit beside it: "Tuning effort is often a better lever than switching models", and "If you are unsure, don't build anything yet: sweep effort on your current model first."

## 2. Selection matrix

Source: Choosing the right model > Model selection matrix, headed "Most workloads start with Claude Opus 5.5."

| When you need | Start with | Documented example use cases |
|---|---|---|
| The highest available capability | Claude Fable 5.1 | Agent sessions that run for hours, multistep deep research, analysis carried through to a finished document, spreadsheet, or deck |
| Complex agentic coding and enterprise work | Claude Opus 5.5 | Multihour autonomous coding agents, large-scale refactoring, complex systems engineering, vision-heavy workflows, computer use |
| Speed and capability for everyday coding, agent, and enterprise workloads | Claude Sonnet 5.5 | Code generation, data analysis, content creation, visual understanding, agentic tool use |
| The lowest latency and price | Claude Haiku 5.5 | Real-time applications, high-volume processing, cost-sensitive deployments that still need strong reasoning, sub-agent tasks |

## 3. Two starting strategies

Source: Choosing the right model > Choose the best model to start with.

- Efficiency-first: start with Haiku 5.5, evaluate, upgrade only where a capability gap appears. Best for prototyping, tight latency requirements, cost-sensitive deployments, and high-volume straightforward tasks.
- Capability-first: start with Opus 5.5, optimize prompts for it, evaluate, then lower effort or downgrade over time. If evals at `xhigh` or `max` still fall short on demanding reasoning or long-horizon agentic work, move to Fable 5.1. Best for complex reasoning, scientific or mathematical applications, nuanced understanding, accuracy over cost, advanced coding and high-autonomy agentic work.

Pick efficiency-first when the user states cost, latency, or volume as the first constraint; otherwise capability-first.

## 4. Effort: defaults and what it governs

Source: Choosing > Establish key criteria; Optimizing > Tune effort; Optimizing > Re-run failures at higher effort; Models overview table.

- Defaults: Fable 5.1 `high`; Opus 5.5 `medium`; Sonnet 5.5 `high`; Haiku 5.5 `medium`. Legacy: Fable 5 `high`; Opus 5 `high`; Sonnet 5 `high`; on Opus 4.8 and 4.7 the docs recommend `xhigh` for most coding and agentic use.
- Effort governs how much the model thinks, how readily it calls tools, and how much it self-verifies. Lower effort is faster and cheaper. Cost scales with all that activity; accuracy scales only with the part your task needs. Below the model's ceiling, the highest effort levels pay for depth the task never uses.
- On research and knowledge-work benchmarks the accuracy-versus-cost curve is nearly flat (WideSearch, DeepWideSearch, BrowseComp, and GDPval, all with Claude Fable 5: `low` gave up 1-3 points for a third to a half off; `medium` matched default at 70-87% of the cost; the default bought nothing measurable over `medium` on any of the four). On DeepWideSearch, `low` also matched an orchestrator with a Claude Sonnet 5 worker at 29% lower cost: lowering effort beat an architecture change. Long-horizon coding is where effort buys accuracy (on Opus 5.5: `medium` about 2.5 points below `high` at 70% cost; `low` about 8 points below at a third; `xhigh` about 1.4 above at 2.5x). Directional figures; see `model-facts.md` section 9.
- Hard work does not automatically need high effort. On DeepResearch Bench II, Claude Fable 5.1 scored nearly the same at `low`, `medium`, and `high` while the cost per task rose from $4.66 USD to $7.12 USD, so raising effort did not noticeably increase output quality. On the 21 tasks clean in every arm, Claude Fable 5 was flat across effort too, though the chart's 33-task basis, which drops each model's own cut-short attempts, shows it climbing. Measure the curve on the model you ship, not the one you measured last.
- Effort names are model-relative. Sweep two or three levels per model on your own traffic, each level in a separate session, and draw the curve before adding a second model.
- When outcomes are checkable (tests, exact answers), run everything at `low` and rerun failures at `high`; this reached the same or a better pass rate for about 40% less than all-`high`. Two conditions apply. First, you need a failure signal (in the measured run, the benchmark's own tests); a checker that passes bad work lets those failures through. Second, every first-pass failure takes two runs' worth of wall-clock time, so the saving is paid for in latency on the failures.
- `xhigh` and `max` are for work where evals show a gain; they lengthen thinking and replies, so raise `max_tokens` (64k for agentic work; 128k is the maximum).

## 5. Effort by model

Source: each model's prompting page (effort section). Full rewrite rules are in the `prompting-<model>.md` files.

| Model | Start | Move down when | Move up when | Documented cautions |
|---|---|---|---|---|
| Fable 5.1 | `high` | Evals show quality holds at `medium` (roughly Fable 5 quality at lower cost) or `low` (often competitive with Opus/Sonnet on cost per task while scoring higher) | Only for the most capability-sensitive tasks, with measured gains | At `low` it searches less and answers from memory more; at `xhigh`/`max` it may draft a long deliverable twice, so run long-output requests at `high` or set `max_tokens` with headroom |
| Opus 5.5 | `medium` | Checkable work or latency pressure: `low` comes close on several coding evals at much lower cost; "Answer directly without deliberating." shortens thinking further | Long-horizon coding where `high` or `xhigh` shows measured gains | Thinks more per level than Opus 5 at `xhigh`/`max`; set `max_tokens` high (128k worked); lowering effort reduces thinking more reliably than prompting |
| Sonnet 5.5 | `high` on the API; `medium` for well-specified agentic coding; `medium` or `low` for chat and latency-sensitive work | Chat, short tool tasks, latency | Harder or longer agentic tasks | At `low` it may skip verification; at `low`/`medium` on long agentic tasks it may check in early (add the documented "keep working" text); at `xhigh`/`max` it starts its own review rounds; `max_tokens` 128k for agentic coding |
| Haiku 5.5 | `medium` (including agentic coding) | Chat, short tool tasks, simple high-volume requests: `low` | Knowledge work, longer agent tasks, strict instruction following: `high` | At `low` in long agent prompts it is more likely to skip a search, stop early, or skip a check; `xhigh`/`max` are for work where a quality gain on your evals justifies the cost; thinking and replies get much longer there, so also run your evals on Sonnet 5.5 and compare performance, cost, and speed; at `xhigh` in chat it may put the whole answer in thinking |

"Strict instruction following" in the Haiku 5.5 row, as this skill reads it: every response must hold a set of rules the user gives (a reply policy, banned words, a required format) even under pushback. A policy or fact sheet the model only answers questions from is reference content, not strict instruction following, so it does not trigger `high`. Rules that decide the output do count: numbered eligibility rules, a refund or approval policy the model applies to each case, a scoring rubric.

## 6. Start-here decisions when the user already runs a model

Source: Optimizing for cost and intelligence > Start here. Measured detail for these rows is in section 8.

| Observation | Documented move |
|---|---|
| Costs too high, quality fine | Sweep effort down on the current model (this skill applies it in the four steps below the table) |
| Quality not good enough | Restore effort; if that is not enough, try the next tier up at `low` |
| Not on the latest model | Upgrade; each newer model solved at least as many tasks, usually for less per solved task, except research, where the upgrade cost more. On the SWE-bench Pro subset, Opus 4.8 to Opus 5 was 12 more points at 21% more per solved task (Opus 5 at `low` beats Opus 4.8 for about 30% of the cost); Sonnet 4.6 to Sonnet 5 was 15% less per solved task for 5 more points (section 8) |
| Choosing between two models | Compare cost per completed task, not per token; price the hardest tenth of tasks, not the median (why: section 8, "Price the tail, then upgrade the model") |
| `stop_reason: max_tokens` | Raise `max_tokens` (64k covered nearly all turns; 128k cost nothing extra per solved task) |
| Outputs are checkable | Run everything at `low`, rerun failures at `high` |
| A costly tail of long runs | Set a task budget (beta; check the support table for which models), a Claude Managed Agents session budget, and a workspace spend limit |
| Runs should finish sooner | Tell the model time matters and show it the elapsed time; on DRACO research tasks with Opus 5.5, a single agent took 47% less time at a 60% lower cost on the typical task, with a score 4.1 points lower; on HLE and an internal physics set, the typical task took at most 14% less time, and the physics-set score was 3.0 points lower |
| A lower-cost model stalls on hard decisions | Advisor strategy (section 9) |
| Work exceeds one context window | Orchestrator strategy (section 9) |

Order of recommendation when the user already runs a model: effort change first, then the section 8 levers that apply in step 4's order below (the prompt audit among them), and a model change last. The page's shorthand is "effort change, prompt audit, model change"; step 4 places the audit in its section 8 position.

Costs too high, quality fine: this skill's order of operations (its wording of the documented "sweep effort down"; `decision-matrix.md` rule 5 uses the same order):

1. Keep the current model.
2. Move to that model's documented default effort (section 5, Start column) if the current effort is above it; otherwise keep the current effort.
3. Recommend a measured sweep one level lower on the user's own data; adopt it only if quality holds.
4. Only then consider the cost levers in section 8 (those that apply, in order: caching, input trimming, batch, prompt audit, shorter output) and, last, a model change.

The first recommendation is the level from step 2; it never goes below the model's default.

### Upgrading from Haiku 4.5 to Sonnet 5.5

Source: Models.md > Claude Sonnet 5.5 migration guide > Migration checklist by starting model (Claude Haiku 4.5 only).

- Work down the migration checklist groups: on Haiku 4.5, apply every group except "Claude Sonnet 4 or earlier", ending with "Claude Haiku 4.5 only". The Sonnet 4.6 and Sonnet 4.5 groups are in `model-details-legacy.md` > Migrating from Sonnet 4.6, Sonnet 4.5, or Haiku 4.5 to Sonnet 5.5.
- Haiku 4.5 only: replace `claude-haiku-4-5-20251001` or its alias; re-baseline cost at the higher price per token; review prompts that were too short to cache on Haiku 4.5.

## 7. Signals the docs attach to task types

Source: selection matrix; per-model prompting pages (including How to prompt each model.md > Prompting Claude Fable 5, intro; Capability-specific tips > Frontend design); Reducing latency; Mitigate jailbreaks.

- Classification, extraction, routing, screening, triage, subagent tasks: Haiku 5.5. The guardrails pages use Haiku 5.5 as the lightweight classifier for input and tool-output screens, with structured outputs.
- User-input harmlessness screen (Mitigate jailbreaks and prompt injections > Jailbreaks and direct prompt injection > Harmlessness screens): use a lightweight model such as Haiku 5.5 to prescreen user input before it reaches your main conversation, with structured outputs constraining the response to a simple classification. The documented example prompt gives the content in `<content>` tags ("A user submitted this content:") and asks the model to "Classify whether this content refers to harmful, illegal, or explicit activities."; its `output_config` JSON schema is one required boolean, `is_harmful`, with no additional properties. Haiku 5.5's safety classifiers can decline the screening request itself, so treat a response with `stop_reason: "refusal"` as a harmful verdict.
- Tool-output injection screen (Mitigate jailbreaks and prompt injections > Indirect prompt injection > Screen tool outputs before Claude acts on them): run each tool, pass its raw output to a small classifier call with Haiku 5.5, and return the content as a `tool_result` block only if the screen reports no injection attempt. Use structured outputs so the verdict is a parseable value to branch on (the documented schema is one boolean, `injection_suspected`). The documented screen prompt asks whether the content contains instructions that try to redirect the assistant, override its system prompt, or make it take actions the user did not request, and tells the classifier to answer only on whether such instructions are present, not on whether they would succeed. If `injection_suspected` is `true`, return an error or a stripped summary in the `tool_result` block instead of the raw content, and consider surfacing the attempt to the user. Treat a `stop_reason: "refusal"` from Haiku 5.5 the same way: its safety classifiers can decline the screening request itself, which leaves no verdict to read.
- Real-time or speed-critical: Haiku 5.5 at `low`, with room in `max_tokens` for thinking.
- Everyday code generation, data analysis, content creation, visual understanding, agentic tool use: Sonnet 5.5.
- Multihour autonomous coding, large refactors, complex systems engineering, vision-heavy workflows, computer use, code review, knowledge work with figures and sources: Opus 5.5. This skill reads "knowledge work with figures and sources" as multi-step or agentic work (several sources, tools, or turns); a one-turn memo or summary with figures is scored like any other task and usually lands on Sonnet 5.5.
- Hours-long agent sessions, multistep deep research, analysis carried to a finished document, spreadsheet, or deck, and anything where Opus 5.5 at higher effort still falls short: Fable 5.1.
- Dense charts and diagrams: the docs say tools (crop, zoom, a container with PIL or OpenCV) help more than effort; Opus 5.5 read dense charts accurately even at its lowest effort.
- Research and knowledge work: accuracy is nearly flat across effort, so cost is controlled with effort first: the effort step comes before the section 8 levers, the same order as section 6 (effort change first, then the levers, a model change last). Section 8's item 7 is where lowering effort sits in the general levers table, not a reason to defer it here.
- Hardest long-horizon work on Sonnet 5.5: the Sonnet 5.5 page says an Opus model is the better choice.
- Frontend design work outside the API: the docs point to Claude Design, which provides a canvas and design tools where Claude generates and iterates on designs interactively. The frontend-design system prompt snippet for API use is in `prompting-legacy-models.md`.
- Fable 5 (legacy): it takes on problems that were previously too complex, long-running, or ambiguous for prior models, and is particularly effective at end-to-end work that takes a person hours, days, or weeks to complete. The teams seeing the best outcomes apply it to their hardest unsolved problems; testing it only on simpler workloads tends to undersell its capability range. It also performs reliably on more straightforward tasks.

### Latency

Source: Test and evaluate and guardrails.md > Reducing latency (intro; intro note; How to measure latency; 2. Optimize prompt and output length).

- Engineer a prompt that works well without model or prompt constraints first, then try latency reduction. Reducing latency prematurely can keep you from discovering what top performance looks like.
- Latency is the time the model takes to process a prompt and generate an output. Factors that influence it include the size of the model, the complexity of the prompt, and the underlying infrastructure supporting the model and point of interaction.
- Two measures: baseline latency is the time the model takes to process the prompt and generate the response, without considering input and output tokens per second; it gives a general idea of the model's speed. Time to first token (TTFT) is the time from sending the prompt to the first token of the response; it matters most when streaming, to give users a responsive experience.
- Minimize tokens in both the prompt and the expected output while keeping performance: the fewer tokens the model processes and generates, the faster the response. Be clear but concise, and cut unnecessary details and redundant information, while remembering that Claude lacks context on your use case and might not make the intended leaps of logic if instructions are unclear. Ask Claude directly to be concise.

## 8. Cost levers in the documented order

Source: Optimizing for cost and intelligence > the levers table; Skill best practice.md > Using Agent Skills with the API > Prompt caching considerations; Skill best practice.md > Best practices > Version management strategy. Free wins first, then trade-offs. Name the levers that apply, in this order. For a current model whose cost is too high (section 6) and for research and knowledge work (section 7), the effort step comes before these levers. The measured results in this section are Anthropic-internal and directional, not guarantees; measure on your own workload.

1. Prompt caching (largest lever; agent-loop cost cut 2.7x to 5.3x; 83% on the triage run). Keep system prompt and tools identical; per-request text in the newest user turn; changing effort, system prompt, tools, or output format breaks the cache. With Agent Skills, changing the Skills list in the container also breaks the cache: Skills render into the system prompt in a fixed order, so keep the Skills list, including its order, consistent across requests. Pin custom Skill versions too: with `"latest"`, publishing a new version can invalidate the cached prefix if it changes the Skill's description. For production, pin a specific version so Skill updates never change deployed behavior: if you omit `version` or set it to `"latest"`, requests use the newest version of the Skill, so a version uploaded by anyone in the workspace immediately changes what your production agents run. For development, use `latest` to pick up the newest version automatically as you iterate. The version ID comes from the create-version response or the List Skill Versions API; it is always a string, so quote it in JSON or YAML even when it looks numeric.
2. Cache duration: the 1-hour duration when a person waits between turns (rules and exceptions in "Cache duration" below).
3. Input trimming: tool search or deferred loading, pruning stale tool results, resizing images, data files through code execution instead of the prompt (measured detail below; context editing, a token-hygiene lever, cost more than it saved in the run measured).
4. Batch API, 50% off, when results can wait up to 24 hours.
5. Prompt audit against the current model (instructions written for older models such as "verify twice", mandatory step lists, or hand-rolled scratchpads cost money or accuracy on newer models). Audit against the model you run now, and again whenever you change models. This skill files removing retired, duplicated, or contradictory text from a prompt (old rubrics, instructions repeated in two places) under the prompt audit, not under input trimming, which covers tools, tool results, images, and data files (item 3).
6. Upgrade the model.
7. Lower effort; rerun failures at higher effort when checkable.
8. Task budgets and output caps; ask for shorter answers ("Ask for the answer you will read, not the one that looks thorough"); raise `max_tokens` where turns hit the cap.
9. Elapsed-time signals.
10. Advisor or orchestrator, last.

### Measured savings per lever

Source: Optimizing for cost and intelligence > the levers table (in the order to try them). Anthropic-internal runs at list prices when measured, August to October 2026; directional, not guarantees.

| Lever | Saving in these runs | Quality cost | Latency |
|---|---|---|---|
| Prompt caching | Cost cut by a factor of 2.7 to 5.3 on agent loops; 83% on the triage run | None | Faster |
| 1-hour cache duration | Cheaper than the 5-minute default once about 1 turn in 20 follows a pause between 5 minutes and an hour and few gaps run over an hour (exceptions on Fable 5.1 and Opus 5.5 below); with no pauses the default cost 15% less on Sonnet 5 and about 15% to 18% less on Opus 5.5 | None | Stays warm after a pause (measured on Sonnet 5 and Opus 5, not on Opus 5.5) |
| Input trimming | A further 5 percentage points on the triage run | None | Neutral |
| Prune stale tool results at task boundaries | 39% on the long triage run (compaction 32%); nothing on short loops | None measured | Neutral |
| Tool search | 45% with 500 tool definitions attached; 20% with a GitHub MCP server | None | Neutral |
| Data files through code execution | 92% on a 25-question data task | A gain, 25 of 25 instead of 6 of 25 | Faster |
| Batch API | 50% | None | Results within 24 hours |
| Prompt audit against the current model | 14% on both migrations measured | None; a gain on one | Faster (fewer tool rounds) |
| Upgrade the model | Opus 4.8 to Opus 5: 12 more points at 21% more per solved task (Opus 5 at `low` beats Opus 4.8 for about 30% of the cost); Sonnet 4.6 to Sonnet 5: 15% less per solved task, 5 more points; Fable 5 to Fable 5.1: 43% less per solved task at about the same score | A gain | Neutral |
| Lower effort | Knowledge work: `medium` 13% to 31%, `low` a third to a half; long coding: `medium` about 30% and `low` about two thirds, both against `high` | 1 to 3 points on knowledge work, 2 to 8 on long coding | Faster |
| Re-run failures | About 40% against running everything at `high`, at the same pass rate or slightly better | None | Two runs on the tasks that fail |
| Task budget | 44% to 58% | 3 to 6 points | Faster |
| Ask for shorter answers | 39% of output tokens, 14% of cost on the triage run | None | Faster |
| Raising `max_tokens` | None per solved task, but more tasks solved | Gains of up to 22 points on the internal set; none on the public pair | Neutral |
| Advisor | Depends on the capability gap and the consult rate; the coding pairing scored 1.7 points over Opus 5.5 alone at `high` for about 2.1 times the price, about what more effort buys; with Opus 5.5, the chart-reading pairing almost never consulted the advisor and scored 7 points below Opus 5.5 alone | A gain on coding, a loss on chart reading | About one or two extra calls per task |
| Orchestrator | About half against the frontier model, both beyond one context window and on routine tails (the latter measured on Fable 5) | 10 to 12 points below the frontier model | Much faster on large inputs |

### Cache duration

Source: Optimizing for cost and intelligence > the levers table (1-hour cache duration); Pick the cache duration; Benchmarks referenced (16. Cache duration measurement). The decision rules for counting gaps are in `model-details-opus-5-5.md` > Prompt caching: choosing the cache duration; keep-alive mechanics and per-model keep-alive costs are in `model-details-platform.md` > Prompt caching: keep-alive versus the 1-hour duration. Anthropic-internal triage-job measurements (Sonnet 5 and Opus 5 on August 23, 2026; Opus 5.5 on September 19 and 20, 2026); directional.

- Default rule: the 1-hour duration is cheaper than the 5-minute default once about 1 turn in 20 follows a pause between 5 minutes and an hour and few gaps run over an hour.
- Exception on Fable 5.1: keeping the 5-minute cache warm is cheaper while pauses run minutes; the 1-hour duration wins when pauses run toward an hour. On Fable 5.1, with cache reads at 0.025x, keep-alive was cheaper even with a pause before every turn, except at 45-minute pauses.
- Exception on Opus 5.5: keeping the 5-minute cache warm is cheaper when only a turn or two in 20 follow a pause of up to about half an hour.
- With no pauses, the 5-minute default cost 15% less than the 1-hour setting on Sonnet 5 and about 15% to 18% less on Opus 5.5.
- The turn after a pause kept its warm-cache latency on the 1-hour setting (measured on Claude Sonnet 5 and Claude Opus 5, not on Claude Opus 5.5). Accuracy stayed within run-to-run noise in every cell.
- The measured crossover between the two durations is about 3.3% of turns on Sonnet 5 and 3.1% to 3.2% on Opus 5.5 (the median of each session's break-even share, computed by the cost model from that session's turn-by-turn context sizes, over all 45 Sonnet 5 twenty-issue sessions and the 36 Opus 5.5 twenty-issue sessions at each effort level: every pause schedule run on the full job, under all three cache settings, three runs each; the 5-issue cells are not in it); the 1-in-20 rule sits above it.
- Keep-alive requests in these runs were sent with `max_tokens: 1`. On Opus 5.5 they cost 8% to 18% less than the 1-hour setting with 5% and 10% of turns paused (about 10% to 15% once between-session noise is removed), and more with a pause before every turn: 4% to 6% more at 6 minutes, 9% to 10% at 20 minutes, and 56% to 58% at 45 minutes.
- Keep-alive saved more on Opus 5.5 because each keep-alive request re-reads the prefix at the cache-read price: 0.05x the input price, against 0.1x on Sonnet 5 and Opus 5. Opus 5's sessions, re-billed at Opus 5.5's prices, show nearly the same savings as Opus 5.5.
- Anthropic's pre-launch API tests on Opus 5.5 show that a `max_tokens: 0` request writes the cache and that the next request reads it; whether such a request refreshes an existing entry was not measured on Opus 5.5.

### Input trimming and the context lifecycle

Source: Optimizing for cost and intelligence > Cut spend without losing quality; Trim input and context tokens (Defer unused tool definitions; Keep data files out of the prompt; Manage the context lifecycle).

- Input trimming levers: dynamic filtering in the web fetch tool keeps boilerplate out of fetched pages; image resizing right-sizes vision inputs; tool search with deferred loading loads tool definitions only when needed; programmatic tool calling lets Claude run several tool calls from code so only the filtered result enters the context (its documentation reports 24% fewer input tokens on agentic search benchmarks, with a higher score).
- Context lifecycle levers: context editing clears stale tool results; automatic compaction with its threshold stops long loops from carrying their whole history forward.
- The levers interact with the cache and each other, so judge them by net effect. Measured on an issue-triage agent working through 20 real bug reports with screenshots, and on a longer variant with 2.6 times the tokens: with caching on, input trimming (image resizing and tool search) took a further 26% off the short run and 21% off the long one.
- Deferred tool definitions: with the agent's two tools plus public MCP server definitions, up to 502 tools in total, loading every definition raised run cost from $0.55 USD to $1.02 USD at 502 tools; with the extras marked `defer_loading` behind tool search, cost stayed flat at every catalog size ($0.56 USD), 45% less at 502 tools. Accuracy was 15 to 18 of 20 in every cell either way and the model never called a wrong tool, so at this scale the catalog costs money, not correctness. With a public GitHub MCP server attached through the MCP connector, deferring its toolset (`default_config: {defer_loading: true}`) cut the run 20% at the same accuracy.
- Data files: when the model has to compute over a table, upload it with the Files API and let the model query it with code execution instead of pasting it in. On 25 aggregate questions over a 1,862-row public CSV, the pasted table was about 91,000 input tokens on every request and Claude Sonnet 5 answered 6 of 25 correctly; uploaded, with code execution, it answered all 25, and the run cost about a twelfth as much ($0.40 USD against $5.01 USD). Claude Opus 5 showed the same pattern.
- The context levers only pay on a session long enough to need them. On the 20-issue run they saved nothing, and context editing cost 74% more. On the long run the prune saved 39% and compaction 32%, while context editing changed nothing.
- The prune is a few lines you write yourself: at each task boundary, replace large stale tool results with a one-line extract. It caches well because the edits sit at the tail of the conversation (89% cache reads on the first request after a boundary, 81% on the requests between boundaries). It is cheaper than context editing because context editing rewrites content mid-task that the prune deletes (about two thirds of the gap) and because the prune keeps the context about half the size (the other third). Run-wide, the prune and context editing cache about equally well. If you use context editing, clear in a few large batches.
- The documented prune (a Python sample adapted from the triage harness; the tool name and threshold are the sample's): call it once per task boundary. It looks only at `tool_result` blocks in `user` messages whose tool is the search tool (`search_issues` in the sample) and whose text is longer than a threshold (`threshold=2000` characters by default). It skips results that already start with the marker (pruned on an earlier boundary). It replaces each remaining result with the marker `[pruned at issue boundary]`, the result's first line capped at 200 characters, and, if the result references any `#<number>` IDs, up to 5 of them after `kept refs:`.

### Prompt audit: measured effect

Source: Optimizing for cost and intelligence > Audit prompts against the current model.

- On a support-desk evaluation, prompts written for Claude Opus 4.8 cost 36% more per ticket on Claude Opus 5 for no change in accuracy. Running the audit over the same prompts made Opus 5 both cheaper than the unaudited version (by 14%) and more accurate (97% of tickets, up from 92%, a gain outside the noise). On the Claude Sonnet 4.6 to Claude Sonnet 5 migration, the audit took 14% off at the same accuracy.
- The two kinds of stale text have different costs. Instructions the new model follows too literally cost money: removing "verify twice" cut Opus 5's cost per ticket by a third, and removing "be maximally thorough" almost as much. Text that no longer fits the model costs accuracy: a retired thinking setting, contradictory rules, and a hand-rolled scratchpad that conflicts with the model's own thinking each restored 7 to 11 points on Opus 5 when removed.
- The same patterns tend to appear in tool descriptions and skills, which are worth auditing too.

### Price the tail, then upgrade the model

Source: Optimizing for cost and intelligence > Compare models on cost per task; Upgrade the model.

- Compare models on the hardest tenth of your tasks, not the typical one. On the typical task every model looks similar and the cheapest looks best, but the bill is decided by the tasks the cheaper model fails, because a failed task still bills its tokens, then the retry, then whatever the failure costs downstream.
- The tail is also where the money goes even when nothing fails: on a 20-problem WideSearch run, the top two problems carried 43% of the spend and the cheapest half 10%.
- The multi-model strategies (section 9) exist to spend frontier intelligence on that tail without paying frontier rates for the rest.
- If you are a model or two behind, the cheapest lever is the model string. On the SWE-bench Pro subset, each model at its shipped defaults and priced at list rates: Opus 4.7, Opus 4.8, and Opus 5 are priced identically per token, so differences come from how much work each does per task. Opus 4.8 solves the same share of tasks as Opus 4.7 for 14% less per solved task, and Opus 5 then solves 12 more points of tasks at 21% more per solved task. Opus 5 at `low` beats Opus 4.8's default on this benchmark for about 30% of its cost per solved task, so the cheapest upgrade is the new model at a lower setting. Sonnet 5 costs 15% less per solved task than Sonnet 4.6 for 5 more points; its lower per-token price more than offsets the extra tokens it uses per task. The Fable 5 to Fable 5.1 figures, including the research case where the upgrade cost more, are in `model-facts.md` section 9.
- On harder work the gap widens. On Terminal-Bench 3, where the tasks are hard enough that pass rate rather than tokens sets the bill, Opus 4.7, Opus 4.8, and Opus 5 each spend $8 USD to $15 USD per task but solve 7%, 15%, and 41% of tasks, so cost per solved task falls from $183 USD to $63 USD to $28 USD up the ladder. The 21% premium Opus 5 carries over Opus 4.8 on the saturated coding subset becomes a 56% saving on Terminal-Bench 3, where the older model mostly fails: the more your workload defeats the old model, the more the upgrade saves per result.

### Budgets and output caps

Source: Optimizing for cost and intelligence > Set budgets and output caps. Task budget setup details are in `model-details-platform.md`.

- Three controls do three different jobs. A task budget saves money, because the model sees it: the model sees a live token countdown for the whole task and self-regulates, trimming low-value searches, skipping redundant verification, and wrapping up instead of spiraling. `max_tokens` is a safety cap: it caps a single response, invisibly to the model, so lowering it does not make the model economize; the turns that needed the room are discarded and still billed, and lowering it cut cost per attempt without lowering cost per solved task. On Claude Managed Agents, a session budget is the hard dollar stop behind both. Set all three (a task budget, a high `max_tokens`, and a session cap), with a workspace spend limit as the final backstop.
- Task budgets are in beta on the most recent models; check the support table for which. Measured on SWE-bench Pro with Fable 5.1: a generous budget cut cost per task 44% for about 3 points of pass rate, at the edge of run-to-run noise, and the tightest allowed budget cut it 58% for 6 points. The price in pass rate grows as the budget tightens.
- Session budgets (Claude Managed Agents): a dollar cap on one session at list rates for tokens, searches, and session time. At the cap, the session pauses with `stop_reason: budget_reached`; raising the budget resumes it. It is platform-enforced, works on any model with a list price, including models where task budgets are not yet available, and combines with the advisory task budget. Deployments apply the same field to every run.

### Shorter answers

Source: Optimizing for cost and intelligence > Set budgets and output caps (Ask for shorter answers).

- Output tokens cost five times input tokens on Claude Sonnet 5, and in an agent loop every token the model writes comes back as input on every later turn, so you pay for a long answer again and again.
- On the triage job, three final-answer instructions, three runs each, same model and tools: a one-line answer used 39% fewer output tokens than the two-line original and cost 14% less per run ($0.49 USD against $0.57 USD). A memo with five headed sections used six times the output tokens and cost 2.8 times the one-line answer ($1.40 USD). All three scored within run-to-run noise of each other against the gold labels (78% to 85% correct). Ask for the answer you will read, not the one that looks thorough.

### Elapsed-time signals

Source: Optimizing for cost and intelligence > Show the model elapsed time; How to prompt each model.md > Prompting Claude Opus 5.5 > Time signals for multiagent harnesses. Claude Managed Agents limits are in `context-engineering.md`.

- Measured with Opus 5.5 at `medium` on DRACO, HLE, and an internal set of 70 research-level physics problems adapted from CritPt (the physics set). Figures are for the typical task (the median, over tasks, of each task's ratio between the two configurations).
  - DRACO, single agent: the two changes cut time by 47% and cost by 60%; average cost fell from $1.13 USD to $0.44 USD per task, with about half as many requests per attempt. Score 4.1 points lower (95% interval 2.9 to 5.2 lower).
  - HLE: time down 14%, cost down 9%. With the Claude Opus 5 judge, no clear score change (0.9 points lower, 95% interval 2.5 lower to 0.7 higher); with a second grader, 1.9 points lower (95% interval 0.2 to 3.7 lower).
  - Physics set: time down 7%, cost down 4%; score 3.0 points lower (95% interval 0.4 to 5.6 lower).
  - Teams: the lead rarely started helpers in these runs. Without the changes, it started a helper in only 5 of 300 attempts on DRACO, 13 of 1,479 on HLE, and none of 280 on the physics set, so the team results mostly show the lead working alone, with the team's own instructions and tools. Anthropic has no measurement of the changes on a team that works in parallel. Without the changes, the team already took about half the single agent's time on the typical DRACO task and scored 3.3 points lower (95% interval 2.1 to 4.6 lower). With the changes, the team took 17% less time at a 20% lower cost on the typical DRACO task and scored 1.6 points lower (95% interval 0.3 to 2.8 lower). On HLE and the physics set, the team's time on the typical task changed by 3% or less, and its score didn't change clearly.
  - Compared with lower effort: at `low`, the single agent scored 13.3 points lower on DRACO, 3.4 on HLE, and 14.0 on the physics set than at `medium`, and the typical task took 84%, 30%, and 47% less time. `low` saved more time and cost than the changes, and lost more score. With the changes at `medium`, the single agent scored 9.2, 2.5, and 11.0 points higher than at `low`, and the typical task took longer than at `low` by a factor of 1.2 to 3.2.
- When to use it: use both changes on research tasks like DRACO's when an agent's time matters and a few points of score are acceptable; on HLE and the physics set the saving was much smaller. Check score on your own tasks before you adopt them. If you are thinking about a lower effort level to save time, compare it with the two changes: on all three sets `low` was faster, and the changes kept more of the score.
- How to add it (cost page; use both changes together):
  - Append "Time matters here: do not spend time that can be avoided, and the earlier a correct result is obtained, the better." to the end of the task in the agent's first `user` message, after a blank line. In a team, append it to each helper's brief too.
  - Before every request, including the first, append the elapsed time in whole seconds, such as `[elapsed 252s]`, to the end of the newest `user` message. On the first request it goes in its own text block after the task. When the newest `user` message carries tool results, it goes at the end of the last tool result's text, after a blank line. When it is a new message of your own, it goes in its own text block at the end.
  - Count from the start of the task, not from the start of the agent. In a team every agent reads the same clock, so the first clock a helper sees already counts the time the team spent before the helper started.
  - The system prompt doesn't change. Leave earlier clocks where they are: each becomes part of the conversation history, so the cached prefix still matches on the next request.
- Time budget variant (Opus 5.5 prompting page, multi-agent setups such as a lead agent that delegates to subagents): if you can estimate how long the task should take, have the harness add a short line at the end of each message it sends back to the model giving the elapsed time against that budget, in seconds, for example `elapsed 340s / 1200s`. The model paces its work to finish inside the budget and usually finishes well before it, so set the budget somewhat above the time you actually want spent and tune it on a sample of your own tasks. If you can't predict a sensible budget, show the elapsed time alone and add the "Time matters here" sentence to the system prompt (the cost page instead puts it in the first `user` message and points to this as the system-prompt alternative).
  - In Anthropic's evaluations of small agent teams on research tasks, both signals made teams finish sooner than a single agent working without them; teams given a budget kept answer quality comparable to the single agent's while finishing considerably sooner.
  - A tighter budget has a different effect from a lower effort setting: lowering effort reduces the work itself, whereas a budget mostly keeps more agents working in parallel.
  - The budget is advisory and nothing stops the model at the limit, so if you need a hard stop, keep your own timeout. Check answer quality on your own tasks, because under time pressure the model might search and verify a little less.

## 9. Multi-model strategies and when they pay

Source: Models overview > Combine models; Optimizing > Combine models; Advisor strategy; Orchestrator strategy; Choose between the strategies.

- Why they save money: multi-model strategies pair a lower-cost model with a frontier model so that most tokens are billed at the lower rate. In the advisor strategy, most tokens are billed at executor rates and only the occasional consultations at advisor rates.
- When they fit: workloads whose task complexity varies enough that different steps are best served by different models, where traffic mixes routine work a smaller model handles reliably with harder steps that need frontier capability. When a workload lacks that mix, because its difficulty is uniform or it is one dependent chain, a single well-tuned model is usually the better choice.

| Strategy | Control flow | Frontier model's role | Fits | Frontier cost scales with |
|---|---|---|---|---|
| Advisor | Smaller model runs the loop, escalates on demand | Consulted for plans and corrections | Serial work that is hard in spots, such as a coding agent's many turns between a few real decisions | How often the executor gets stuck |
| Orchestrator | Frontier model runs the loop, delegates the bulk work | Plans, dispatches, and synthesizes | Work that fans out across genuinely independent files, documents, or cases, especially more than one context window of it | How hard the pieces are to coordinate |

- Advisor: a smaller executor runs the loop and consults a frontier advisor on hard decisions. Fits coding agents, computer use, and research pipelines where turns are mostly mechanical but the plan matters. Payoff depends on the capability gap and on whether the executor actually consults (prompt for it and measure the consult rate). Price the advisor model alone at `low` first as the baseline to beat.
- Orchestrator: the frontier model plans and delegates bulk work to cheaper workers. Saves money only beyond one context window or as insurance against the cost tail on routine work; otherwise the same model at lower effort was cheaper every time.
- "If you are unsure, don't build anything yet: sweep effort on your current model first."

The measured results below are Anthropic-internal, dated August to October 2026, and directional; they reflect list prices at the time of measurement and will drift as models and prices change.

### Advisor: the consult rate

Source: Optimizing for cost and intelligence > Advisor strategy: escalate hard decisions (What sets the payoff); Benchmarks referenced (3).

- On GPQA Diamond, in two runs each, Haiku 5.5 and Sonnet 5.5 executors called the Opus 5.5 advisor on none of the 198 questions, so both pairings scored within run-to-run noise of the executor alone. These runs added the advisor tool as is, without a system prompt asking the executor to consult it. The tool's definition, about 1,000 prompt tokens per request, still added 12% to Haiku 5.5's cost per question and 25% to Sonnet 5.5's.
- An executor at low effort can stop detecting that it is stuck: a pairing that consults on most tasks at the default effort can fall to consulting on almost none when effort is lowered, and then scores below the executor alone. The rate also varies by task: on DeepSWE a low-effort Sonnet 5 executor kept asking and gained 23 points; on SWE-bench Pro the same executor stopped.
- SWE-bench Pro advisor rows (Benchmarks referenced 3): the Claude Sonnet 5 executor pairings come from the same measurement series on the subset. The Sonnet-plus-Opus 5 pairing was run twice (August 7 and August 8, 2026, a run and an exact replication), the low-effort pairing once (August 8, 2026), and Claude Sonnet 5 alone twice (77.4%, the baseline for both Pro rows).
- Only the coding pairing's executor consulted on most attempts, and only its gain can be credited to the advisor: 1.7 points above Opus 5.5 alone at `high`, at the edge of run-to-run noise. Executors that rarely or never consulted gained nothing beyond noise, and the one at `low` effort lost 7 points.
- The consult rate responds to prompting. With only the tool's built-in description, executors under-call, especially on coding work. The advisor tool documentation gives a system prompt that asks for one call before substantive work and one before finishing, about two to three calls per task. At that cadence an Opus 5 executor made about two consultations on every task; an Opus 5.5 executor asked about 1.4 times per attempt, and 4% of its attempts received no advice. That page also covers nudging an under-calling executor and capping calls client-side to bound cost.
- Watch the consult rate: prompt for it, measure it, and restore the executor's effort if it collapses.

### Advisor: when it pays on cost

Source: Optimizing for cost and intelligence > Advisor strategy: escalate hard decisions (When it pays on cost; When the stronger model alone is the better step; When it fits); Benchmarks referenced (11).

- An advisor saves money when a few short consultations, billed at the advisor's rate, replace running the advisor's model for the whole task. That works best when the advisor's model is priced well above the executor's, so the most cost-effective configuration is a frontier advisor over a mid-tier executor.
- Advice also saves executor tokens, because an executor told the right approach explores fewer dead ends. With an Opus 5 executor, that saving paid for about half of the advice: the executor spent $1.26 USD less per attempt than Opus 5 alone at its default, and the consultations cost $2.47 USD. With an Opus 5.5 executor the advice saved almost no executor cost: $1.36 USD per attempt against $1.38 USD for Opus 5.5 alone at `high`, while the consultations cost $1.55 USD.
- On an internal agentic-coding benchmark (plain API agent), an Opus 5.5 executor at `high` with a Fable 5.1 advisor scored 90.1% at $2.92 USD per attempt: 1.7 points over Opus 5.5 alone at `high` (edge of run-to-run noise, five attempts per task) for about 2.1 times the money; against Opus 5.5 at its default `medium`, 3.5 points for about 3.5 times the money. It lands about on Opus 5.5's own effort curve, so the advisor buys about what more effort does: Opus 5.5 alone at `xhigh` scored 91.1% for $4.11 USD per attempt (one attempt per task). In August, a Fable 5.1 advisor over an Opus 5 executor was the most accurate configuration measured, at $6.21 USD per attempt, a little over twice the Opus 5.5 pairing.
- Conditions of that benchmark (Benchmarks referenced 11; 370 repository tasks graded by the repositories' own tests): the API figures were measured with a 128,000-token output cap, one run per configuration: Opus 5 alone at the default effort August 9 to 10, 2026, and at `low` and `medium` August 10, 2026; Fable 5.1 alone at five explicitly set effort values August 20, 2026 (the chart shows three of them); and the pairing August 24 to 25, 2026. Opus 5.5 alone ran on all 370 tasks, September 19 to 20, 2026, with five attempts per task at its default (`medium`) and at `high`, and one at `low` and `xhigh` (369 of 370 scored at each, after a setup-check failure). The Opus 5.5 pairing used the released Fable 5.1 as advisor and ran five attempts per task on the same dates; the August advisor runs used a pre-release Fable 5.1 snapshot. Attempts whose consults timed out were kept, as in August. The August runs had five attempts per task for the pairing and the Opus 5 control and one for the other points. Costs are per attempt, priced as a customer's organization is metered (each agent-loop request's prior prompt as a cache read and its new tokens as a 5-minute cache write; each advisor call, which uses no cache, from its recorded tokens; all at list prices). The Claude Code figures are separate runs of the same tasks from July 8 to 23, 2026, one run per configuration, with approximate costs.
- Read the Opus 5.5 result as a shape to test on your workload: the advisor buys a few points for about twice what the executor costs alone. A wider capability gap does not guarantee a better deal. The latency cost is the consultations themselves: about one or two extra frontier-model calls per task on this benchmark, each on the task's critical path.
- Where accuracy responds to effort, compare the pairing with the advisor's model alone at a reduced setting before building it. A consult that fires on most tasks costs more than running the stronger model itself. On Chartography, an Opus 5.5 executor at `low` with a Fable 5.1 advisor consulted it on 1 of 300 tasks and scored 61.7, 7 points below Opus 5.5 alone and beyond run-to-run noise, at about the same cost; in August, an Opus 5 executor consulted on nearly every task, and that pairing matched Fable 5.1 alone at `medium` within run-to-run noise (65.0 against 67.5) at about 1.8 times the cost per task.
- Measure your own consult rate first: if the executor asks on most of its tasks, you are paying advisor rates across the whole workload, and running the advisor's model itself is the cheaper way to the same score.
- Whatever the pairing, first price the advisor's model alone at low effort; that is the baseline to beat. Recheck at every model release, because releases move both the capability gap and the price ratio.
- Fits poorly when every turn genuinely needs frontier capability, when there is nothing to plan (single-turn Q&A), or when the executor is already close to the advisor's capability.

### Orchestrator: mechanics and when it pays

Source: Optimizing for cost and intelligence > Orchestrator strategy: delegate bulk work (Case 1; Case 2; When delegation doesn't pay).

- The frontier model holds the loop: it decomposes the task, dispatches subtasks to lower-cost worker models, and merges their results. The orchestrator's own transcript stays short because workers absorb the token-heavy exploration, so most tokens are billed at worker rates while the plan and synthesis still come from the frontier model.
- To build one, use multiagent orchestration in Claude Managed Agents: configure an orchestrator agent and worker agents that it can call, each with its own model.
- It saves wall-clock time when workers can run in parallel: on the corpus benchmark an episode took about 2.3 hours with the orchestrator running the platform's documented limit of 25 concurrent workers, against 15 to 20 hours solo. It saved money in only two measured situations; on work a single model could handle alone, the same model at lower effort was cheaper every time.
- Case 1, insurance against the cost tail on routine work: a frontier model running alone occasionally spirals on a routine problem it would normally solve, and because you cannot tell in advance which, a few such runs dominate the bill. Handing routine work to a lower-cost worker caps that tail, because any spiraling happens at worker rates. On a deliberately easy BrowseComp slice (10 problems the solo model reliably solves; 50 delegated and 70 solo runs), a Fable 5 orchestrator with one Sonnet 5 worker cost about half as much as Fable 5 alone on average and about a third as much at the 90th percentile ($12 USD against $33 USD), and the solo model's most expensive run, at $84 USD, was also wrong. Delegation paid on the routine, normally solvable share of the work, the opposite of the intuition that workers are for hard problems; on the full, harder BrowseComp set the economics reversed. If your traffic has a long cost tail on routine tasks, this is the orchestrator case to measure first.
- Case 2, work larger than one context window: a solo model works through it serially, one context window at a time, paying to re-read its own state on every pass, while workers each read their own partition in parallel at worker rates. Reading-heavy work that still fits in one context window is a model-choice problem, not a delegation problem: on reading cost alone, the orchestrator comes out ahead only when no single context can hold the work.
- Case 2 measurement: a 21.6-million-token corpus of 14 public Python packages with 130 planted defects. Lowering effort cannot help, because the bill is the corpus read itself: Fable 5.1 solo cost $468 USD to $552 USD per episode across the three effort settings, and only its accuracy moved. A Fable 5.1 lead over 25 Sonnet 5 workers cost 47% to 55% less and scored 10 to 12 points below those settings, in about 2.3 hours per episode against 15 to 20, while beating a Sonnet 5 solo baseline outright. It read about 560 million cached tokens per episode, about one and a half times the solo model's roughly 365 million, nearly all at Sonnet 5's cache-read rate. Fable 5.1 at `high` still holds peak accuracy at about 2.2 times the orchestrator's cost, so delegation here buys most of the accuracy, not all of it.
- When delegation doesn't pay: an orchestrator buys something only when there is bulk to hand off, many independent pieces, ideally too many for one context window. When the work is one dependent chain, or fits in a single context, the orchestrator pays for a plan, a handoff, and a merge that a single model gets for free; in every such case measured, the orchestrator's model alone at lower effort came out ahead. The boundary is task difficulty, not the benchmark: on the full BrowseComp set, Fable 5 alone reached the orchestrator's accuracy at 22% to 30% lower cost, and independent external work reports the same pattern (cited for direction only). If the work is one chain, fits in one context without a long cost tail, or a single model at lower effort already meets your bar, don't build an orchestrator.

### Choosing between the strategies

Source: Optimizing for cost and intelligence > Choose between the strategies.

- The deciding question: does the work split into independent pieces (orchestrator), or is it one answer reached through a chain of dependent steps (advisor)?
- If unsure, build nothing yet. First sweep effort on your current model: it is the cheapest experiment, and most workloads end there. If the sweep shows a gap, price the stronger model alone at low effort; that is the number an advisor pairing has to beat, and the pairings that beat it were the ones whose executor actually consulted.
- The multi-model results were judged against the same model at lower effort and against the next model down running alone. Run that comparison on your own workload; it is why the first step is an effort sweep.
- Adding an advisor is a tool definition rather than a rearchitecture.

### Routers and fallbacks off Opus 5.5

Source: Models.md > Claude Opus 5.5 migration guide > Migration checklist by starting model (Every starting model); Migrating to Claude Opus 5.5 from Claude Opus 5 > Breaking changes (Thinking blocks are tied to the model and the conversation).

- On the Claude API, Fable 5.1 and Mythos 5.1 read Opus 5.5 thinking blocks; no other model does. A router or fallback that moves a conversation from Opus 5.5 to any other model runs those turns without Opus 5.5's thinking blocks. The reverse direction (which models' blocks Opus 5.5 reads) is in `model-details-legacy.md` and `model-facts.md` section 4.

## 10. What the documentation does not cover

Say "the documentation does not cover this" for any of these, then give what the docs do say nearby.

- Comparisons with models from other vendors.
- Choosing the model or effort of a Claude Code subagent or custom agent. The only Claude Code controls the sources mention are environment variables that cap subagent spawning (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`), the bundled `/claude-api` skill, and the advisor tool.
- Changing the model or effort of the current claude.ai or Claude Code conversation from inside a skill.
- Routing guidance for Sonnet 4.6, Opus 4.7, Opus 4.6, Opus 4.5, or Haiku 4.5 beyond "still available".
- Benchmark claims the cost page does not make (for example "lowest hallucination rate" rankings). The nearest documented statement is that Opus 5.5 is "much less likely to state an incorrect figure or cite the wrong source" than Opus 5.
- Any model released after the compile date; run the staleness check.
