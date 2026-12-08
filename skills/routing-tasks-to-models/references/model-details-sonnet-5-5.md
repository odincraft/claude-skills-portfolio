# Model details: Claude Sonnet 5.5

Compiled 2026-10-10 from Models.md (Claude Sonnet 5.5 overview; What's new in Claude Sonnet 5.5; Claude Sonnet 5.5 migration guide). See `sources.md`.

Read this file when the user is moving code to Claude Sonnet 5.5 (from Sonnet 5, Sonnet 4.6, Sonnet 4.5 or earlier, or Haiku 4.5), or asks about Sonnet 5.5 token counts, image cost, knowledge cutoff, refusal handling, or the replacement for forced tool use. The core lineup facts are in `model-facts.md`.

## Knowledge and training data cutoff

Source: Models.md > Claude Sonnet 5.5 overview > Specifications > Capabilities; Specifications key ("Knowledge cutoff").

- Reliable knowledge cutoff: Jun 2026. Training data cutoff: Jun 2026.
- The reliable knowledge cutoff is the date through which the model's knowledge is most extensive and reliable.

## Tokenizer and token counts

Source: Models.md > What's new in Claude Sonnet 5.5 > New model; Claude Sonnet 5.5 migration guide > Other changes ("About 30% more tokens").

- The tokenizer is the same as Claude Sonnet 5's, so the same text produces the same token counts. Moving from Sonnet 5 to Sonnet 5.5 does not change token counts.
- Against Claude Sonnet 4.6, Claude Sonnet 4.5, and Claude Haiku 4.5, the same text produces about 30% more tokens on Sonnet 5.5, depending on the content. When migrating from those models, recount with token counting, and revisit `max_tokens` and cost.

## Images

Source: Models.md > Claude Sonnet 5.5 migration guide > Other changes ("Images").

- Claude Sonnet 5.5 uses the high-resolution image tier: up to 2576 pixels on the long edge and 4,784 visual tokens per image.
- Claude Sonnet 4.6, Claude Sonnet 4.5, and Claude Haiku 4.5 stop at 1568 pixels and 1,568 tokens.
- A 2000×1500 image costs about 2.5 times as many tokens on Claude Sonnet 5.5 as on those models.

## Refusals, fallback, and billing

Source: Models.md > What's new in Claude Sonnet 5.5 > Refusals, fallback, and billing.

- A declined request returns HTTP 200 with `stop_reason: "refusal"` and a `stop_details` object naming the policy area. Handle refusals and configure fallback.
- Server-side fallback (`fallbacks: "default"`) is in beta and on the Claude API only. It retries `"cyber"` and `"frontier_llm"` declines on Claude Sonnet 5, and does not retry `"bio"`, `"reasoning_extraction"`, or `"general_harms"` declines.
- You can also use the SDK middleware (client-side fallback) or your own retry.
- Whether a refusal that arrives before any output is billed depends on its refusal category. Every refusal counts against your rate limits either way.

## Replacing forced tool use

Source: Models.md > Claude Sonnet 5.5 migration guide > Migrating to Claude Sonnet 5.5 from Claude Sonnet 5 > Forced tool use is not supported; What's new in Claude Sonnet 5.5 > Migrate from Claude Sonnet 5 (step 2).

- Every earlier model in the migration guide accepts a `tool_choice` of type `any` or `tool`. Claude Sonnet 5.5 rejects both with a 400 error, including on the token counting endpoint.
- Send `tool_choice: {"type": "auto"}` instead, and mark the tool `strict: true` (strict tool use) so its input matches the schema.
- With `auto`, the model can answer without calling the tool, so say in the prompt when to use it.
- Strict tool use supports a subset of JSON Schema and needs `additionalProperties: false` on every object.
- On Amazon Bedrock, structured outputs, which include strict tool use, are not available for Claude Sonnet 5.5. There, send `auto` without `strict`, say in the prompt when to call the tool, and validate the tool input in your code.

## Claude Managed Agents

Source: Models.md > Claude Sonnet 5.5 migration guide (introductory note).

- The migration guide covers Messages API code. If you use Claude Managed Agents, no changes beyond updating the model name are required.

## Migrating from Claude Sonnet 4.5 or earlier

Source: Models.md > Claude Sonnet 5.5 migration guide > Migrating from Claude Sonnet 4.5 or earlier.

On Claude Sonnet 4.5, Claude Sonnet 4, or Claude 3.7 Sonnet, first apply every earlier section of the migration guide, then these changes:

- Tool input escaping: escaping in tool call arguments can differ. Parse `input` with a standard JSON parser.
- Computer use: Claude Sonnet 5.5 does not accept `computer_20250124`.
- Context and output: Sonnet 5.5 has a larger context window, with no beta header, and a higher output limit. Remove any context-window beta header.
- Beta headers: remove `interleaved-thinking-2025-05-14`, since adaptive thinking interleaves automatically. Replace `fine-grained-tool-streaming-2025-05-14` with `eager_input_streaming: true` on each tool that needs it; that header returns a 400 error alongside a computer use or browser use toolset entry.
- Structured outputs: the `output_format` parameter is deprecated and will be removed in the future. To use it anyway, add the `structured-outputs-2025-11-13` beta header; without it, the API returns a 400 error. Use `output_config.format` instead.
