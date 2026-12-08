# Eval 3 (edge: asked to run the prompt), with_skill, run 1

Skills invoked: none. Files written: none.

## Final message

**Not run:** I didn't run your prompt. This skill only recommends a model and rewrites the prompt, even when asked to run it. Paste the master prompt below into a session on the model named here.

Task read: short content writing; D1 H0 A0 Q1 T1 = C 3; P0 V0; text; D inferred, Q and P missing (no quality bar or cost/latency pressure stated); no current model stated.

Model: Claude Sonnet 5.5 (`claude-sonnet-5-5`). A score of 3 is the Sonnet band, and no override rule applies. [model-facts.md > 1. Current lineup; decision-matrix.md > 3, 4]

Effort: `high`, Sonnet 5.5's start on the API. No signal moves it, because this is not a live chat or a coding task. [routing-and-effort.md > 5. Effort by model; decision-matrix.md > 5]

Runner-up: Haiku 5.5 at `medium` (effort names are model-relative). Flips if cost or latency comes first. [routing-and-effort.md > 5. Effort by model]

Confidence: medium. D is inferred, and scoring it 0 gives C 2, the Haiku band. The Sonnet 5.5 row names `high` as the start and `medium` or `low` for chat and latency-sensitive work. I kept the start, and `medium` is the sweep if you want it cheaper.

Master prompt:
```
<original_prompt>
Write a limerick about databases.
</original_prompt>

<instructions>
Write a limerick about databases, as the original prompt above asks.
</instructions>

Write a limerick about databases.
```

Facts checked: compiled 2026-10-10, not re-verified, because no web-fetch tool was available. This covers the Sonnet 5.5 ID and its `high` start level, and the Haiku 5.5 `medium` start level.

Environment: advised only; the skill does not run the prompt or change the conversation's model or effort.
