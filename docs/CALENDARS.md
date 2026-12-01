# Multiple calendars

One brief can cover every calendar you have: your company's Outlook, a client's Outlook, your personal Gmail, a family iCloud calendar, a school calendar. It merges them into one day, flags clashes across them (a dentist appointment over a work meeting), and can keep personal calendars to "Busy" only.

Each calendar is one entry in `calendars` in `workspace/config.yaml`. The setup skill fills these in for you; this page explains the options. Subscription links need the FirstMove toolkit: a clone of this repository.

## Pick a route for each calendar

| You have | Route | `via` |
|---|---|---|
| The Google account connected in Claude (or via MCP in Codex) | Connector | `connector` / `mcp` |
| The Microsoft 365 work account connected in Claude | Connector | `connector` / `mcp` |
| A second Google account | Share it into the connected Google account, or use its secret iCal link | `connector` or `ics` |
| Another company's Outlook | Its published ICS link, or have it shared with your main work account | `ics` |
| iCloud | Its public calendar link | `ics` |
| Anything else with an `.ics` / `webcal://` link | The link | `ics` |

A connector is signed in to one account per provider, which is why extra accounts usually come in as subscription links.

## Getting the links

Menu names move around; these were right at the time of writing.

**Google Calendar (any account)**
calendar.google.com → Settings → under *Settings for my calendars* pick the calendar → *Integrate calendar* → copy **Secret address in iCal format**.

**Outlook / Microsoft 365**
outlook.office.com → Settings → Calendar → *Shared calendars* → *Publish a calendar* → choose the calendar and *Can view all details* (or *Can view when I'm busy* for busy-only) → Publish → copy the **ICS** link. Some organisations turn publishing off; then ask a colleague with access to share the calendar with your main account instead, or ask IT.

**iCloud**
On iPhone or iPad: Calendar → Calendars → tap ⓘ next to the calendar → turn on *Public Calendar* → *Share Link*. On a Mac: Calendar → right-click the calendar → *Sharing Settings* → tick *Public Calendar* → copy the link. It starts with `webcal://`; that's fine.

## Storing the links safely
Anyone with one of these links can read that calendar. Treat them like passwords.

1. Put them in `workspace/calendar-links.yaml` (the whole `workspace/` folder is gitignored), one per line:
   ```yaml
   northwind: https://outlook.office365.com/owa/calendar/YOUR-PUBLISHED-CALENDAR/calendar.ics
   family-icloud: webcal://YOUR-ICLOUD-PUBLIC-CALENDAR-LINK
   ```
2. Refer to each one by its short name in `workspace/config.yaml`:
   ```yaml
   calendars:
     - { label: "Northwind (client)", provider: outlook, via: ics, link: northwind, role: work, show: full }
     - { label: "Family iCloud", provider: icloud, via: ics, link: family-icloud, role: personal, show: busy_only }
   ```
3. Paste links into the file yourself rather than into a chat, so they stay out of chat history.
4. If a link leaks, reset it: Google has *Reset* next to the secret address, Outlook lets you unpublish and republish, iCloud lets you turn *Public Calendar* off and on.

## Busy-only calendars
`show: busy_only` turns every event from that calendar into `Busy (<label>)`, with no title, people, or place, in the brief, the dashboard, and memory. The script applies this before the agent ever sees the event. Clashes with work meetings are still flagged.

## Running the fetch
```bash
pip install python-dateutil pyyaml      # once
python3 scripts/fetch_calendars.py       # prints one status line per calendar
```
The `daily-brief` run calls this for you when `ics-calendar` is enabled. It handles recurring events, moved and cancelled occurrences, all-day events, daylight saving, and Outlook's Windows time-zone names.

Things to know:
- **Freshness.** Published links can trail the real calendar; a change made minutes ago may not show yet.
- **Where it runs.** The fetch needs to reach the calendar hosts. Running on your own computer (Claude desktop, Claude Code, Codex) works. A cloud run may block those hosts; if a calendar reports "could not reach the calendar host", run the brief locally or allow the domain in that environment.
