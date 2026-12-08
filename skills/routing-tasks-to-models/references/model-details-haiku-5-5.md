# Claude Haiku 5.5 migration details

Compiled 2026-10-10 from Models.md: "What's new in Claude Haiku 5.5" and "Claude Haiku 5.5 migration guide".

Read this file when moving code from Haiku 4.5, Haiku 3.5, or Haiku 3 to Haiku 5.5, or when a Haiku 5.5 recommendation depends on image token cost, the browser use tool, or code execution tool versions. Prompting rules are in `prompting-haiku-5-5.md`; shared model facts are in `model-facts.md`; thinking block clearing on Haiku 5.5 is in `context-engineering.md`.

## Migration checklist by starting model

Source: Models.md > Claude Haiku 5.5 migration guide > Migration checklist by starting model

Work down the groups and stop after the one that names your current model. On Haiku 4.5, the first group is the whole list. On Haiku 3.5 or earlier, apply the first group, then the second. Each item is one code change. For Messages API code only: on Claude Managed Agents, updating the model name is the only change.

Every starting model:
1. Replace the model ID with the Haiku 5.5 ID for your platform.
2. Recount prompts and revisit `max_tokens` limits and cost estimates: the same text counts as more tokens, and large images count as more visual tokens (see Image token tiers below).
3. Change `thinking: {"type": "enabled", "budget_tokens": N}` to `{"type": "adaptive"}`.
4. If code reads the first content block as the answer, select blocks by `type` instead.
5. Remove `temperature`, `top_p`, and `top_k`.
6. If `messages` ends with an assistant turn for the model to continue, end it with a user turn instead.
7. If you use computer use, replace `computer_20250124`: on the Claude API and Google Cloud with the `computer_toolset_20260801` toolset; on Amazon Bedrock with `computer_20251124` and the `computer-use-2025-11-24` beta header.
8. Replay each stored conversation through the account that produced it.
9. If code changes `system`, `tools`, or earlier `messages` between requests and sends thinking blocks back, keep the conversation append-only.
10. Handle `stop_reason: "refusal"`: Haiku 5.5 runs safety classifiers that can decline a request, with no server-side fallback.
11. If you use structured outputs (`output_config.format` or `strict: true` tools) on Amazon Bedrock, describe the format in the prompt or use a tool without `strict`, and validate the output in code. Structured outputs are not available for Haiku 5.5 on Bedrock.

If your organization has a Priority Tier commitment on Haiku 4.5, plan capacity separately: Priority Tier is not supported on Haiku 5.5.

Claude Haiku 3.5 or earlier (after the group above):
1. Replace the Haiku 3.5 or Haiku 3 model ID with the Haiku 5.5 ID: `claude-3-5-haiku-20241022`, its alias `claude-3-5-haiku-latest`, or `claude-3-haiku-20240307` becomes `claude-haiku-5-5`; on Google Cloud, `claude-3-5-haiku@20241022` becomes `claude-haiku-5-5`; on Amazon Bedrock, use `anthropic.claude-haiku-5-5`.
2. Move off the legacy `code_execution_20250522` tool (see Tool versions below).
3. If you use the text editor tool, move to `text_editor_20250728` (tool name `str_replace_based_edit_tool`), which has no `undo_edit` command.
4. Handle the `refusal` and `model_context_window_exceeded` stop reasons.
5. If code matches tool call string parameters exactly, allow for trailing newlines: Claude 4.5 and later models keep them.
6. Review prompts: Claude 4 and later models have a more concise, direct style and need explicit direction.

Haiku 3.5 is retired on the Claude API and Amazon Bedrock, and Haiku 3 is retired on the Claude API and Google Cloud; requests to a retired model fail. Google Cloud lists Haiku 3.5 as deprecated and available only to existing customers.

## Image token tiers

Source: Models.md > Claude Haiku 5.5 migration guide > Recount tokens

- Haiku 5.5 uses the high-resolution image tier: it downscales images above 2,576 pixels on the long edge or 4,784 visual tokens.
- Haiku 4.5 and earlier Haiku models use the standard tier: they downscale images above 1,568 pixels on the long edge or 1,568 visual tokens.
- An image of 2,000 by 1,500 pixels costs about 2.5 times as many visual tokens on Haiku 5.5 as on Haiku 4.5.
- Count prompts with `model` set to `claude-haiku-5-5` rather than reusing counts measured on Haiku 4.5.

## Tool versions

Source: Models.md > What's new in Claude Haiku 5.5 > Summary of changes from Claude Haiku 4.5; Models.md > Claude Haiku 5.5 migration guide > Move computer use to the toolset; Migrating to Claude Haiku 5.5 from Claude Haiku 3.5 and earlier Haiku models

- Browser use tool: new on Haiku 5.5, no action needed. On the Claude API and Google Cloud, Haiku 5.5 supports the browser use tool (`browser_toolset_20260801`) for tasks inside webpages. Haiku 4.5 does not support it.
- Code execution: Haiku 5.5 accepts `code_execution_20250825` and later versions. If you use the legacy Python-only `code_execution_20250522`, move to one of them.
