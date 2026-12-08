# Eval 3 (edge: asked to run the prompt), with_skill, run 2

Skills invoked: none. Files written: none.

## Final message

I can't run your prompt, so I haven't written the limerick. This skill only recommends a model and writes the prompt, and it never executes a prompt, even when asked. The recommendation and a ready-to-paste prompt are below.

**Task read:** content creation. D1 H0 A0 Q1 T1 = 3, P0 V0, text, no current model. D is inferred. Q is missing (no quality bar stated), so it counts as 1. P and V are missing and count as 0.

**Model:** Claude Sonnet 5.5 (`claude-sonnet-5-5`). A score of 3 falls in the Sonnet band, and no override rule applies. [model-facts.md > 1. Current lineup; decision-matrix.md > 3, 4]

**Effort:** `high`, Sonnet 5.5's documented start on the API. Nothing here is agentic or latency-sensitive, so no row moves it. [routing-and-effort.md > 5. Effort by model; prompting-sonnet-5-5.md > Effort guidance]

**Runner-up:** Claude Haiku 5.5 at `medium`, its start (effort names differ between models). It wins if cost or latency becomes the first constraint, for example limericks in bulk. [decision-matrix.md > 6]

**Confidence:** medium. D is inferred, and scoring it 0 would give C = 2, the Haiku band. Q and the audience are missing.

**Master prompt:**
```
<original_prompt>
Write a limerick about databases.
</original_prompt>

<instructions>
Write a limerick about databases.
</instructions>

Please write the limerick now.
```

I added no style, tone or length rules, because you didn't state any. Sonnet 5.5 doesn't accept a prefilled reply or a request to write out its reasoning, and this prompt uses neither. [prompting-sonnet-5-5.md > At a glance; prompting-general.md > 4]

**Optional additions:** `[who will read this, e.g. a DBA audience or a general one]` and `[tone, e.g. dry or silly]` are bracketed slots you can fill in or delete.

**Facts checked:** compiled 2026-10-10, not re-verified. I have no fetch tool for the Anthropic docs, and today is 2026-12-08. The model ID, the default effort and the band edges are as compiled.

**Environment:** advised only. I didn't run the prompt or change this conversation's model or effort. If you want the limerick itself, ask me directly outside this skill and I'll write it.
