---
module: granola
category: meeting-notes
claude_connector: "Granola"
codex_mcp: granola
---

# Granola

Commitments and decisions from yesterday's meetings. Extractions only, never summaries.

## Fetch
- Notes and transcripts for meetings that ended in the last `brief.lookback_hours`.

## Signal
Apply the system prompt's meeting-notes rule. For each meeting extract:
1. **Commitments**: who, what, by when. The user's own go to memory *Active Commitments*; others' to the user go to *Owed To Me*.
2. **Decisions**: one line each, into *Changed Since Yesterday* (`kind: new`).
3. **Open questions** assigned to the user: `needs_response`.
4. **VIP mentions**: anything a VIP said about the user's work.

Skip any meeting that produced none of these.

## Noise
Small talk, status recaps of things already in other sources, the meeting's general summary.

## Maps to
`items[]` and `changed_since_yesterday[]` with `id: granola:<noteId>:<n>`. Link the note.

## Activity (for standup)
Meetings in the standup period where the user made a commitment or a decision was reached. Kind: `meetings`.

## Settings
None.

## Setup questions
None.

## Fallback
`status: not_connected` or `failed` with a note.
