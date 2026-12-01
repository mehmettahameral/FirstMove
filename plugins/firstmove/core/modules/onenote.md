---
module: onenote
category: docs
claude_connector: "Microsoft 365"
---

# OneNote (via exported pages)

Action items and decisions from the user's OneNote meeting notes.

Claude's Microsoft 365 connector can find OneNote notebooks but cannot open them. This module works with OneNote pages the user exports to Word or PDF into a SharePoint or OneDrive folder, which the connector can read. Without that folder, report `status: not_connected` and continue.

## Fetch
- Word and PDF files in `export_folder` changed in the last `brief.lookback_hours`.

## Signal
Apply the system prompt's meeting-notes rule. Treat unchecked to-do items as commitments.

## Noise
Files the user only opened, older exports of the same page (keep the newest).

## Maps to
`items[]` with `id: onenote:<fileId>`.

## Activity (for standup)
Exported pages the user wrote in the standup period. Kind: `docs`.

## Settings
`export_folder` (SharePoint or OneDrive folder path).

## Setup questions
- OneNote can't be read directly. Do you export meeting pages to Word or PDF somewhere in SharePoint or OneDrive? If so, which folder? If not, skip this module for now.

## Fallback
`status: not_connected` with the note "Export OneNote pages to Word or PDF in SharePoint or OneDrive, then set export_folder".
