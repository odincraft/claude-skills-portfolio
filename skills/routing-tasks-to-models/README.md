# routing-tasks-to-models

Picks one Claude model (Haiku, Sonnet, Opus or Fable) and one effort level for a task by scoring it on a decision matrix, then rewrites your planned prompt into a ready-to-paste prompt for that model. Every model fact cites its source page in `references/sources.md`. It advises only: it never runs the prompt or changes your current model.

**Install:** from a clone of this repo, run `cp -R skills/routing-tasks-to-models ~/.claude/skills/` and start a new Claude Code session.

**Example:** "We get 40,000 support tickets a day and need each tagged with one of 12 categories. Cost matters most. Which model and effort? My prompt: 'Read the ticket and tell me its category.'"
→ Haiku at low effort, a runner-up with the condition that would flip the choice, and a rewritten prompt with the 12 labels and a structured output.

Evals: [`evals/routing-tasks-to-models/`](../../evals/routing-tasks-to-models/) (39 cases).
