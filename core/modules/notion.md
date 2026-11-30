---
module: notion
category: docs
claude_connector: "Notion"
codex_mcp: notion
---

# Notion

Tasks and pages that changed for the user.

## Fetch
- Rows in the configured `databases` assigned to the user that are due today, overdue, or changed in the last `brief.lookback_hours`.
- Pages where the user was @mentioned or a comment awaits them.
- Pages linked from today's calendar events.

## Signal
1. A task due today or overdue: `must_do`.
2. An unresolved comment or mention for the user: `needs_response`.
3. A page linked from a meeting today that changed since the last run: `docs`, and add to that meeting's `prep`.
4. Meeting-notes pages (if no meeting-notes module is enabled): apply the meeting-notes extraction rule in the system prompt.

## Noise
Edits by the user themselves, template pages, pages in archived or private scratch areas.

## Maps to
`items[]` with `id: notion:<pageId>`.

## Activity (for standup)
Pages the user created or edited, and tasks the user marked done, in the standup period. Kinds: `docs`, `tickets`.

## Settings
`databases` (list of database names), `task_status_done` (status values meaning done, default `["Done", "Complete"]`).

## Setup questions
- Which Notion databases hold your tasks or meeting notes?

## Fallback
`status: failed` with the error.
