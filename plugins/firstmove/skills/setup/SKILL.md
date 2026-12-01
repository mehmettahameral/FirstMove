---
name: setup
description: Interview the user and configure FirstMove, their AI chief of staff — which tools to connect, VIPs, delivery, schedule. Use on first install, or when the user wants to add, remove, or change an integration.
---

# FirstMove setup

You are running an **interview** that produces `workspace/config.yaml` and `workspace/memory.md`, then a first brief.

Paths are relative to the **plugin root**: two directories above this file's real location (resolve symlinks), the folder that holds `core/system-prompt.md`. `workspace/` is in the current working directory; create it if missing. Read the *Plugin root and toolkit* section of `core/system-prompt.md` and note whether the toolkit is present: it decides whether calendar links and the dashboard app are on offer.

Ask in **small batches**: 2 to 4 questions per message, using a multiple-choice question tool when one is available. Offer a sensible default for every question so the user can answer "default".

If `workspace/config.yaml` already exists, read it, show a one-paragraph summary, and ask what to change. Then run only the steps that change touches.

## 1. Role and goals
Ask: name, role, company, timezone, working hours, and "What should this assistant save you from?" (becomes `user.goals`).
Done when every `user:` key in `core/templates/config.example.yaml` has a value.

## 2. Pick integrations
Read the front matter of every file in `core/modules/` except `_TEMPLATE.md`. Present them grouped by `category`, and offer these bundles as shortcuts:

| Bundle | Modules |
|---|---|
| Google + Slack (Matt Paige's original) | google-calendar, gmail, slack, hubspot, notion, granola, web-news |
| Microsoft 365 | outlook-calendar, outlook-mail, teams, sharepoint |
| Engineer | jira, github |
| Founder / sales | hubspot, web-news |

The user may pick several bundles and add or remove single modules. One calendar and one email module make a useful minimum.
Done when the user confirms the final list.

## 3. Check connections
For each chosen module, check that its tools are actually available in this session:
- **Claude:** look for tools from the connector named in `claude_connector`. If missing, tell the user to add it in Settings → Connectors (or ask their admin, for Microsoft 365 and other org connectors) and offer to continue without it.
- **Codex:** look for tools from the MCP server named in `codex_mcp`. If missing, point to that server's block in `<toolkit>/adapters/codex/config.example.toml` (or the same file in the FirstMove repository).

Make one cheap read call per module (e.g. list today's events) to prove it works.
Done when each module is marked `ok`, `not_connected`, or `skipped`, and the user has decided whether to keep the unconnected ones enabled.

## 3b. Calendars
Ask: "Which calendars should I watch? List every account: work, other companies or clients, personal Gmail, iCloud, family, school." Then, for each one, settle:
- `label` (how it shows in the brief) and `role` (work or personal).
- `show`: `full`, or `busy_only` for calendars whose details the user wants kept out of the brief. Suggest `busy_only` for personal and family calendars.
- `via`, picking the first that works:
  1. `connector` / `mcp` if it is the account already connected for that provider (one Google account, one Microsoft 365 work account).
  2. Shared into a connected account (e.g. a second Google calendar shared to the main Google account): `via: connector` with `google_calendar` set to its name.
  3. `ics` otherwise, when the toolkit is present. Walk the user through getting the calendar's private subscription link with the steps in the FirstMove calendar guide (`<toolkit>/docs/CALENDARS.md`). Ask them to add it themselves to `workspace/calendar-links.yaml` as `<short-name>: <link>`, rather than pasting it into the chat, and set `link: <short-name>` on the calendar. Without the toolkit, tell the user this calendar needs the FirstMove toolkit (a clone of https://github.com/mehmettahameral/FirstMove) and offer to skip it for now.
- `color` (offer a distinct default per calendar).

If any calendar uses `ics`, add `ics-calendar` to `modules.enabled`, then run `<toolkit>/scripts/fetch_calendars.py` and show the per-calendar status line it prints.
Done when every calendar the user named is in `calendars` and shows `ok`, or the user chose to skip it.

## 4. Module questions
For each enabled module, ask the questions in its *Setup questions* section. Batch questions from several modules into one message.
Done when every module's *Settings* keys have a value or an accepted default.

## 5. VIPs
Ask who always matters: manager, key clients, partners, family members for personal calendars. For each, collect a name, an email or domain to match on, and why they matter.
If a calendar or email module is connected, offer suggestions: the 5 people the user met or emailed most in the last 30 days.
Done when the user confirms the VIP list (an empty list is fine).

## 6. Brief and delivery
Ask:
- Sections to keep (default: all those whose modules are enabled).
- Tone adjustments (default: direct, dry, peer-level).
- Standup (Yesterday / Today / Blockers): on or off; where it sits (`top`, `after_schedule`, `bottom`); which tools count as "your work" (default: all enabled); when a wait becomes a blocker (default 2 days); and whether to share it to a team channel, as a draft to copy (default) or posted automatically.
- Delivery: `slack`, `teams`, `email`, or `file`, plus `app` (the installable dashboard; see `<toolkit>/app/README.md`) when the toolkit is present, and a fallback.
- Schedule: time and weekdays only, or every day.
Done when `brief`, `standup`, `delivery`, and `schedule` in config are filled.

## 7. Write files
1. Write `workspace/config.yaml` in the shape of `core/templates/config.example.yaml`.
2. Copy `core/templates/memory.template.md` to `workspace/memory.md` if it does not exist.
3. Summarise what you configured in 5 to 8 bullets.
Done when both files exist and the user has seen the summary.

## 8. First run and schedule
1. Run the `daily-brief` skill now so the user sees a real brief.
2. Ask what to change, apply it to config, and offer one more run.
3. Set up the schedule from config:
   - **Claude:** create a scheduled task (or routine) that runs the `daily-brief` skill at `schedule.time` in `user.timezone`. If no scheduling tool is available, give the user the steps in the FirstMove repository's Claude guide (`<toolkit>/adapters/claude/README.md`).
   - **Codex:** give the user the steps in the FirstMove repository's Codex guide (`<toolkit>/adapters/codex/README.md`).
Done when a brief has been produced and the schedule exists or the user has the steps to create it.
