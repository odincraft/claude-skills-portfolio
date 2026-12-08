# Eval 1 (high-volume classification), baseline, run 2

Skills invoked: claude-api. Files written: none.

## Final message

**Use Claude Haiku 5.5 (`claude-haiku-5-5`) at `low` effort.** Move up a tier only if a labeled test set shows it falls short.

**Why Haiku 5.5**
- It costs $0.10 per 1M input tokens and $0.50 per 1M output tokens. That is 20x cheaper on input than Sonnet 5.5 ($2.00) and 40x cheaper than Opus 5.5 ($4.00).
- Picking one of 12 categories is a single-call classification task. The larger models' extra reasoning rarely helps here.
- Those prices are from the skill's table, cached 2026-11-03, so check current pricing before you commit.

**Effort and thinking**
- Haiku 5.5 defaults to `medium` effort with thinking on, so set `output_config: {effort: "low"}` explicitly. Otherwise you pay for reasoning tokens you don't need.
- You can also turn thinking off, since it can be disabled at `high` effort or below. Only do that if accuracy holds in testing.

**Estimated cost**
- I assumed about 1,000 input tokens per ticket (the ticket plus your category definitions) and about 50 output tokens. That is my assumption, so replace it with your real token counts.
- The estimate comes to about $5 per day, or roughly $150 per month, for 40,000 tickets.
- Opus 5.5 would run about 40x that on input.

**Ways to cut cost further**
1. **Message Batches API:** it is 50% cheaper. Use it if tickets can wait for asynchronous processing instead of needing an instant tag.
2. **Prompt caching:** cache the static category definitions and put the ticket text last. It only helps if the shared prefix reaches the model's minimum cacheable length, which is 512 to 4,096 tokens depending on the model. Check `usage.cache_read_input_tokens` to confirm it's working.
3. **Structured output:** use `output_config.format` with a JSON schema whose category is an `enum` of your 12 labels. This guarantees a valid label and keeps output tokens tiny. Set `max_tokens` to around 64.

**Your prompt**
"Read the ticket and tell me its category" doesn't list the 12 categories or say what format to answer in. That produces wordy or inconsistent output, which costs tokens and hurts accuracy. Include:
- the 12 categories, each with a one-line definition
- tie-break rules for tickets that fit two categories
- an instruction to return only the label

**Validate before you scale**
Run about 500 hand-labeled tickets through Haiku 5.5 and check accuracy. If it misses your bar, you have two options in order of cost:
- Raise effort to `medium` first.
- Route only the low-confidence or ambiguous tickets to Sonnet 5.5, which keeps most traffic on the cheap model.

I can write the classification script with the SDK, or build an eval harness to measure accuracy and cost on your tickets. Tell me which language you use.
