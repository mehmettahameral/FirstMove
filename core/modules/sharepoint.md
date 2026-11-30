---
module: sharepoint
category: docs
claude_connector: "Microsoft 365"
codex_mcp: ms365
---

# SharePoint and OneDrive

Documents that changed for the user or that today's meetings depend on.

## Fetch
- Files shared with the user in the last `brief.lookback_hours`.
- Files linked from today's calendar events.
- Files in `sites_to_watch` modified in the window by someone other than the user.
- Comments or @mentions for the user in Word, Excel, or PowerPoint files, where the connector exposes them.

## Signal
1. A file linked from a meeting today that changed since the last run: `docs`, and add a line to that meeting's `prep` saying what changed.
2. A file shared with the user by a VIP: `docs`, `vip: true`.
3. A comment or mention awaiting the user: `needs_response`.

## Noise
Files the user edited themselves, auto-saved versions with no content change, files in personal OneDrive scratch folders.

## Maps to
`items[]` in `docs` or `needs_response`, with `id: sharepoint:<driveItemId>`.

## Activity (for standup)
Documents the user created or meaningfully edited in the standup period (skip auto-saves and single-character edits). Kind: `docs`.

## Settings
`sites_to_watch` (list of site names).

## Setup questions
- Which SharePoint sites should I watch?

## Fallback
`status: failed` with the error.
