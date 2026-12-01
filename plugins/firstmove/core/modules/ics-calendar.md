---
module: ics-calendar
category: calendar
claude_connector: "none (needs the FirstMove toolkit)"
codex_mcp: none
---

# Calendar subscription links (iCloud, extra Google and Outlook accounts)

Brings in any calendar that has an iCal (`.ics`) subscription link: iCloud, a second Gmail account, another company's Outlook, a school or club calendar. This is how one brief covers calendars from many accounts.

## Fetch
Needs the toolkit (see *Plugin root and toolkit* in `core/system-prompt.md`).
1. Run `<toolkit>/scripts/fetch_calendars.py`. It reads every `calendars` entry with `via: ics`, takes each link from `workspace/calendar-links.yaml` (key named in `link`), expands recurring events, converts times to `user.timezone`, applies `show: busy_only`, and writes `workspace/cache/calendars.json`.
2. Read `workspace/cache/calendars.json`. Each event already carries `calendar`, `title`, `start`, `end`, `all_day`, `busy_only`, and (for full calendars) `location`, `organizer`, `attendees`.
3. Without the toolkit, or when you cannot run code, report every `via: ics` calendar as `status: skipped` with the note "needs the FirstMove toolkit", and continue.

## Signal
Same as `google-calendar.md` *Signal*, then the system prompt's *Multiple calendars* rules: merge duplicates, flag conflicts across calendars, keep busy-only calendars opaque.

## Noise
Events marked free (`free: true` in the cache), cancelled events (the script already drops them).

## Maps to
`schedule[]` with `id: ics:<label-slug>:<uid>:<start>` and `calendar: <label>`.

## Activity (for standup)
Same as `google-calendar.md` *Activity*, for calendars with `show: full` only. Kind: `meetings`.

## Settings
Per entry in `calendars`: `link` (key in `workspace/calendar-links.yaml`), or `path` (a local `.ics` file, for testing).

## Setup questions
Asked in the setup skill's calendar step.

## Fallback
The script writes `status` per calendar. Copy each failure into `sources` as `module: "calendar:<label>"` with its note. Subscription links can lag the real calendar by hours; when an event looks stale, say so in its `prep`.
