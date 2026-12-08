# Eval 1 (high-volume classification), baseline, run 1

Skills invoked: claude-api. Files written: none.

## Final message

**Use Claude Haiku 5.5 (`claude-haiku-5-5`) at `low` effort, and test it on your own tickets before committing.** It's the cheapest current model, and classifying a ticket into 12 categories rarely needs deep reasoning.

**Cost estimate**

These use the prices in my cached model table (dated 2026-11-03). I assumed about 800 input tokens per call (ticket plus category list) and about 20 output tokens. Your real token counts will change the totals.

| Model | $/1M in / out | Approx. cost per day (40k tickets) |
|---|---|---|
| Haiku 5.5 | $0.10 / $0.50 | about $4 |
| Sonnet 5.5 | $2 / $10 | about $72 |
| Opus 5.5 | $4 / $20 | about $144 |

That's roughly $110/month on Haiku, versus about $2,200 on Sonnet. Using Haiku at low effort also avoids paying for thinking tokens.

**Settings**
- **Effort:** set `output_config: {effort: "low"}` explicitly. Haiku 5.5 defaults to `medium`, and thinking is on unless you turn it down.
- **Output:** use structured outputs (`output_config.format` with an enum of your 12 labels) so the reply is always a valid category. Set `max_tokens` to about 256 or lower. Don't force `tool_choice`.
- **Batch API:** if tickets don't need an instant tag, batching takes 50% off, bringing it to about $55/month.
- **Prompt caching:** the shared instructions and category list can be cached, but only if that prefix is long enough (the minimum is model-dependent, 512–4096 tokens). A short prompt won't cache, and it doesn't matter much at this price.

**Your prompt**
"Read the ticket and tell me its category" doesn't name the 12 categories. The model has to guess your labels, which hurts accuracy more than model choice does. Instead:
- List the 12 labels, each with a one-line definition.
- Add one or two examples for the categories that are easy to confuse.
- Say what to do with tickets that fit none or several, for example pick the primary issue or use an "other" label.

**How to verify before rollout**
1. Label about 300–500 real tickets by hand, covering all 12 categories.
2. Run Haiku 5.5 at low effort and check accuracy per category.
3. If it falls short, try `medium` effort next. Only then move to Sonnet 5.5.
4. If Sonnet 5.5 is much more accurate, you could send only low-confidence or ambiguous tickets to it. Keep that share small, since it costs about 20× more per ticket.

If you tell me your typical ticket length and whether results are needed in real time, I can tighten the cost estimate. I can also draft the classification prompt and an eval script if you want.
