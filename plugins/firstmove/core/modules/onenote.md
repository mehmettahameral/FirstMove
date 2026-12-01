---
module: onenote
category: docs
claude_connector: "none"
codex_mcp: ms-graph
---

# OneNote (optional, advanced)

Action items and decisions from the user's OneNote meeting pages.

Claude's Microsoft 365 connector does not read OneNote: notebooks appear in search, but opening them fails. To use this module, connect a separate Microsoft Graph MCP server with the `Notes.Read` permission (see `adapters/codex/config.example.toml` in the FirstMove repository for the shape; the same server works in Claude as a custom connector). Without one, the user can export pages to Word or PDF into SharePoint and use the `sharepoint` module.

## Fetch
- Pages in `notebooks` modified in the last `brief.lookback_hours`.

## Signal
Apply the system prompt's meeting-notes rule. Also treat unchecked To Do tags as commitments.

## Noise
Personal pages outside `notebooks`, pages the user only viewed.

## Maps to
`items[]` with `id: onenote:<pageId>`.

## Activity (for standup)
Pages the user wrote in the standup period. Kind: `docs`.

## Settings
`notebooks` (list of notebook names).

## Setup questions
- Which notebooks hold your meeting notes?
- Do you have a Microsoft Graph MCP server connected? If not, skip this module for now.

## Fallback
`status: not_connected` with the note "OneNote needs a Microsoft Graph MCP server".
