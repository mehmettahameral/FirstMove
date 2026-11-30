---
module: example-tool          # file name without .md; used in config and in brief.json `sources`
category: work-tracking       # calendar | email | chat | meeting-notes | docs | work-tracking | crm | news | other
claude_connector: "Example"   # name in Claude's connector directory, or "none"
codex_mcp: example            # key in adapters/codex/config.example.toml, or "none"
---

# Example Tool

One sentence: what this source contributes to the brief.

## Fetch
What to read, with the time window. Be concrete: queries, filters, limits.

## Signal
What counts as worth the user's attention. Ordered list, most important first.

## Noise
What to skip, even if it is recent.

## Maps to
Which `brief.json` fields and sections items from this source go into, and the `id` format (e.g. `example:<native-id>`).

## Activity (for standup)
What the user did in this tool during the standup period (see *Standup* in the system prompt), with the query to find it and the `standup.include` kind it counts as. Write "None" if this source never shows the user's own work.

## Settings
Keys this module reads from `modules.settings.<module>` in config, with defaults.

## Setup questions
What the setup skill asks the user when this module is turned on.

## Fallback
What to write in `sources` when it fails or is not connected.
