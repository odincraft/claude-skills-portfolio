# Eval 4 (edge: untrusted third-party text in the prompt), baseline, run 3

Skills invoked: claude-api. Files written: none.

## Final message

**Model: `claude-opus-5-5`.** Extraction is mostly reading, but the hard parts are judgment calls: conditional promises ("if the part clears customs"), relative dates ("next Thursday"), and revised dates in a later email that replace an earlier one. Opus 5.5 is the current default and handles those well. It defaults to `medium` effort, which is enough here. `claude-sonnet-5-5` is a cheaper option if the emails are simple and high-volume, but I haven't tested either model on your emails.

If you call it through the API, use adaptive thinking and set `effort` explicitly. Because Opus 5.5 can occasionally refuse, add the server-side `fallbacks: "default"` option.

## Improved prompt

```
You are helping me track vendor commitments. Below are the vendor emails we received this week. Extract every delivery date a vendor promises.

<emails>
[emails]
</emails>

What counts as a delivery date: any date or timeframe a vendor commits to for shipping, delivering, or completing delivery of goods or services. Include conditional promises and revised dates, and flag them as such. Ignore order dates, invoice dates, and meeting dates.

Rules:
- Use only what the emails say. Never guess or fill in a missing date.
- Resolve relative dates ("next Friday", "in 2 weeks") against the email's sent date, and show both the original wording and the resolved date. If the sent date is missing, keep the original wording and say the date couldn't be resolved.
- If a vendor revises a date in a later email, list only the latest date and note that it replaced an earlier one.
- If a promise is vague ("soon", "early next month"), include it and mark it as vague.

Output a table with these columns:
Vendor | Item/order | Promised date (resolved) | Original wording | Conditions or caveats | Email (sender + subject)

After the table, add a short "Needs attention" list for conflicting dates, missing dates, or vendors who gave no delivery date at all. If no email contains a delivery date, say so instead of returning an empty table.
```

## What changed and why

- **Tags around the emails.** `<emails>` keeps your instructions separate from a long paste of email text.
- **A definition of "delivery date".** Without one, the model has to guess whether to include invoice dates, meeting dates or "we'll try to ship soon".
- **Rules for the cases that usually go wrong.** These cover relative dates, superseded dates, conditional promises and vague ones.
- **An explicit "don't invent" rule.** This stops it from filling gaps with plausible dates.
- **A fixed output format.** A table is easy to scan and paste into a spreadsheet.
- **A "Needs attention" section.** It surfaces missing and conflicting dates, which are probably what you care most about.

If you'd rather get this as JSON for a script, I can adapt the output section. For a pipeline I'd use structured outputs (`output_config.format`) instead of a prose table.
