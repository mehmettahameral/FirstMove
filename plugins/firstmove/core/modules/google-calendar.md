---
module: google-calendar
category: calendar
claude_connector: "Google Calendar"
codex_mcp: google-workspace
---

# Google Calendar

Today's shape: meetings, conflicts, and what to prepare.

## Fetch
- Every entry in config `calendars` with `provider: google` and `via: connector` or `mcp`. Without a `calendars` list, read the primary calendar.
- Events from the start of today to the end of `brief.lookahead_days` (default: today plus tomorrow morning), in `user.timezone`.
- A connector is signed in to one Google account. Calendars from a second Google account either get shared into this account (then list them here by name in `google_calendar`) or come in through `via: ics` (needs the FirstMove toolkit; see its calendar guide, `docs/CALENDARS.md`).
- For each event: title, start, end, attendees with response status, description, attached or linked documents, conferencing link.

## Signal
1. Events with a VIP attendee.
2. Overlapping events (fill `conflict_with` on both).
3. External meetings (an attendee outside the user's email domains): add a prep line naming the company and the last open thread with them, if another module has one.
4. Events changed or added since the last run (compare with memory *Log*): note in *Changed Since Yesterday*.
5. Meetings with no agenda and 3+ attendees: prep note "No agenda; ask for one or decline".
6. A working day with under 2 hours free between `working_hours`: note in Headline.

## Noise
Declined events, all-day "Out of office" markers from others, focus blocks (list them, but give no prep), recurring events the user has marked optional.

## Maps to
`schedule[]` with `id: gcal:<eventId>` and `calendar: <label>`; apply the system prompt's *Multiple calendars* rules. Deadlines in event titles ("Submit X by 5pm") also become a `must_do` item.

## Activity (for standup)
Meetings in the standup period the user accepted, organised, or attended that produced an outcome (from notes, transcripts, or follow-up messages). A meeting alone is not an accomplishment; its outcome is. Kind: `meetings`.

## Settings
Per entry in `calendars`: `google_calendar` (calendar name inside the account, default primary).

## Setup questions
Asked in the setup skill's calendar step.

## Fallback
`{ "module": "google-calendar", "status": "failed", "note": "<error in one line>" }`. Keep the Schedule section with a one-line note instead.
