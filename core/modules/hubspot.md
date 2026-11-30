---
module: hubspot
category: crm
claude_connector: "HubSpot"
codex_mcp: hubspot
---

# HubSpot

Deals and relationships that moved, and who the user owes a follow-up.

## Fetch
- Deals owned by the user (or in `pipelines`) modified in the last `brief.lookback_hours`: stage, amount, close date, last activity.
- Deals with a close date in the next 14 days.
- Tasks assigned to the user due today or overdue.
- Contacts and companies for today's external meetings (match by attendee email domain).

## Signal
1. A deal changed stage, amount, or close date: `pipeline`.
2. A deal at or above `min_deal_value` with no activity in 14 days: `pipeline`, memory *At Risk*.
3. A close date this week: `must_do` if an action is needed.
4. Overdue HubSpot tasks: `must_do`.
5. Context for external meetings: add to the matching `schedule[].prep`.

## Noise
Marketing contact updates, automated sequence emails, deals below `min_deal_value` that only had a property touched.

## Maps to
`items[]` in `pipeline` or `must_do`, with `id: hubspot:deal:<id>`. Link the deal record.

## Activity (for standup)
Deals the user moved, and logged calls or emails the user made, in the standup period. Kind: `deals`.

## Settings
`pipelines` (list, default all), `min_deal_value` (number, default 0).

## Setup questions
- Which pipelines matter to you?
- What deal size is worth a line in your brief?

## Fallback
`status: failed` with the error; drop the Pipeline section.
