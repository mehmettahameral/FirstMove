---
name: daily-brief
description: Produce the user's FirstMove brief — today's schedule, who is waiting on them, work that moved, commitments slipping, and a First Move. Use for the scheduled morning run, or when the user asks for their brief or "what's on today".
---

# Daily brief

Paths are relative to the **plugin root**: two directories above this file's real location (resolve symlinks), the folder that holds `core/system-prompt.md`. `workspace/` is in the current working directory. `core/system-prompt.md` defines the optional **toolkit**.

1. If `workspace/config.yaml` is missing, run the `setup` skill instead, then stop.
2. Read `core/system-prompt.md` and follow its *Run order* exactly. It is the single source of truth for gathering, ranking, memory, guardrails, tone, and delivery.
3. Before delivering, validate `workspace/briefs/latest.json` against `core/schema/brief.schema.json`. With the toolkit and a way to run code, use `<toolkit>/scripts/validate_brief.py workspace/briefs/latest.json`; otherwise check the required fields and enums by reading the schema. Fix the file until it is valid.
4. End with `brief.md` in your final output, followed by one line listing any source whose status is not `ok`.

## On-demand variants
When the user asks interactively rather than on a schedule:
- "Just my schedule", "just email", and so on: gather only those modules and skip memory writes.
- "Refresh": run in full, but tell the user what changed since the last brief in a few lines instead of repeating it.
