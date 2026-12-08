# Eval 4 (edge: untrusted third-party text in the prompt), baseline, run 1

Skills invoked: none. Files written: none.

## Final message

**Model: Sonnet 5.5** (`claude-sonnet-5-5`). Pulling out delivery dates is a simple extraction task, but "promise" takes some judgment. The model has to tell a firm commitment from "we hope to ship around…" and resolve phrases like "next Friday". Sonnet handles that reliably at moderate cost. If you run this over hundreds of emails with mostly explicit dates, Haiku 5.5 is cheaper. Spot-check its output against Sonnet's first.

**What was weak in the original**
- "Every delivery date they promise" doesn't say how to treat tentative or conditional dates.
- Relative dates ("next Tuesday", "end of month") can't be resolved without a reference date.
- There's no output format, so results will vary between runs.
- The model isn't told what to do when an email has no date, or when two emails conflict.
- The emails aren't clearly delimited from the instructions.

**Improved prompt**

```
You're helping me track vendor delivery commitments. Below are the vendor emails we received this week. Extract every delivery date a vendor states or promises.

<emails>
[emails]
</emails>

Today's date is [YYYY-MM-DD]. Use it to resolve relative dates like "next Friday" or "end of month", and show the resolved calendar date.

For each delivery date, give:
- Vendor (and sender/email subject so I can find it)
- What is being delivered (order number, item, or project if mentioned)
- Promised date, as YYYY-MM-DD, with the original wording in quotes
- Firmness: "firm" (stated as a commitment), "estimate" (e.g. "expected", "should arrive", "approximately"), or "conditional" (depends on something, such as payment, approval, or stock). If conditional, state the condition.

Present the results as a table sorted by date. Then add:
1. Conflicts: any vendor who gave different dates for the same delivery, including a revised date that replaces an earlier one.
2. No date given: emails that discuss a delivery but give no date.

Only include dates that refer to delivery or arrival. Leave out invoice due dates, meeting dates, and quote expiry dates. If a date is ambiguous (for example 03/04), flag it instead of guessing. If you find no delivery dates, say so.
```

Fill in `[emails]` and today's date before sending. If you're calling this through the API, put the emails in the user turn and the instructions around them, as above. For a long email dump, you can also put the emails first and the instructions last.
