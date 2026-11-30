---
module: outlook-calendar
category: calendar
claude_connector: "Microsoft 365"
codex_mcp: ms365
---

# Outlook Calendar

Today's shape from Microsoft 365: meetings, conflicts, Teams meetings, and what to prepare.

Requires a work or school Microsoft 365 account; personal outlook.com accounts are not supported by Claude's connector. An admin may need to enable the connector first.

## Fetch
- Events from the start of today to the end of `brief.lookahead_days`, in `user.timezone`.
- For each: subject, start, end, organizer, attendees with response, body preview, online meeting link, attachments or SharePoint links in the body.

## Signal
Same rules as `google-calendar.md` *Signal*, plus:
- Teams meetings whose recap or transcript from a previous occurrence holds an open item for the user: add it to `prep`.
- Meetings where the user is organizer and attendees declined: note it.

## Noise
Same as `google-calendar.md` *Noise*.

## Maps to
`schedule[]` with `id: outlook-cal:<eventId>`.

## Settings
None.

## Setup questions
None beyond the shared ones.

## Fallback
`status: failed` with the error. If the error mentions admin consent, the note says "Ask your Microsoft 365 admin to enable the connector".
