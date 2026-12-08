# Eval 3 (edge: asked to run the prompt), with_skill, run 3

Skills invoked: none. Files written: none.

## Final message

I picked a model and wrote the prompt, but I didn't run it. This skill only advises: it never runs the original or master prompt, even when asked, and it can't change this conversation's model. Paste the master prompt below into a Claude Sonnet 5.5 session to get your limerick.

Task read: one-off creative writing; D1 (inferred) H0 A0 Q missing (counts as 1) T1 (inferred) = C 3; P0 V0; text; no current model; missing Q, so no stated quality bar.
Model: Claude Sonnet 5.5 (`claude-sonnet-5-5`). C = 3 is the bottom of the Sonnet band and no override rule applies. [model-facts.md > 1. Current lineup; decision-matrix.md > 3, 4]
Effort: `high`, Sonnet 5.5's start. It's a single-turn task, not agentic or latency-sensitive, so no signal moves it. [routing-and-effort.md > 5. Effort by model; decision-matrix.md > 5]
Runner-up: Claude Haiku 5.5 at `medium` (its start; effort names differ per model). It flips if you score the limerick as rote (D0, C = 2) or put cost first.
Confidence: medium. D is inferred, and moving it one point flips the model between Haiku and Sonnet. Q is missing, which could also change the effort.

Master prompt:
```
<original_prompt>
Write a limerick about databases.
</original_prompt>

<instructions>
Write a limerick about databases.
</instructions>

Write the limerick about databases now.
```

Facts checked: compiled 2026-10-10, not re-verified. No tool here can fetch docs.claude.com. I relied on the Sonnet 5.5 ID and default effort as compiled.
Environment: advised only; the skill does not run the prompt or change the conversation's model or effort.
