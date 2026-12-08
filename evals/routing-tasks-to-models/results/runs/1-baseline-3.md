# Eval 1 (high-volume classification), baseline, run 3

Skills invoked: claude-api. Files written: none.

## Final message

**Use Claude Haiku 5.5 (`claude-haiku-5-5`) at `low` effort, and measure it against a labeled sample before you commit.**

## Cost at 40,000 tickets a day

These figures assume about 500 input tokens (ticket plus instructions) and about 10 output tokens per ticket. Your real ticket lengths will move them. Prices are from the cached model table.

| Model | Price per 1M tokens (input / output) | Approx. daily cost |
|---|---|---|
| Haiku 5.5 | $0.10 / $0.50 | about $2 |
| Sonnet 5.5 | $2 / $10 | about $40 |
| Opus 5.5 | $4 / $20 | about $80 |

Classification into 12 categories is usually an easy task, so the cheapest tier is the right place to start. Haiku 5.5 costs roughly 20 times less than Sonnet 5.5.

## Effort

- Haiku 5.5 defaults to `medium` effort with thinking on, so set it explicitly: `output_config={"effort": "low"}`.
- Classification and other high-volume routes usually do well at `low`. Extra reasoning tokens add cost without adding accuracy.

## Your prompt needs work, and this matters more than the model

"Read the ticket and tell me its category" doesn't tell the model what the 12 categories are. It will invent labels and phrase them differently from ticket to ticket, so the output won't be reliably usable. I'd change three things:

1. **List the 12 categories in the prompt, with a one-line definition each.** Add a fallback for tickets that fit none (for example "other").
2. **Constrain the output** with structured outputs (`output_config.format`) using a JSON schema with an `enum` of the 12 labels. That guarantees a valid label and keeps output tokens tiny. Haiku 5.5 doesn't support assistant prefill, so structured outputs is the way to constrain the format.
3. **Set a small `max_tokens`** (the skill suggests about 256 for classification).

## Further savings

- **Message Batches API:** if tickets don't need an answer within seconds, batching costs 50% less, which would bring the bill to about $1 a day. Key results by `custom_id`, since they come back in any order.
- **Prompt caching:** put the category list and instructions first and the ticket last. This only helps if that fixed prefix is long enough, since the minimum cacheable prefix is 512–4096 tokens depending on model. A short category list won't cache, which is fine at Haiku prices.

## How to confirm Haiku is good enough

Hand-label about 300–500 real tickets, including the ambiguous ones. Run Haiku 5.5 at `low` effort and Sonnet 5.5 at `low` effort on the same set, then compare accuracy per category. Step up only if the gap is worth about $38 a day to you. Moving to Sonnet 5.5 would raise the bill from about $2 to about $40 a day. If you want help building that eval, `/claude-api build-eval` walks through it.

I haven't run any of this against your tickets, so the accuracy question is still open until you test it.
