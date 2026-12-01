---
module: teams
category: chat
claude_connector: "Microsoft 365"
codex_mcp: ms365
---

# Microsoft Teams

Mentions, unanswered chats, channel decisions, and meeting recaps.

## Fetch
- 1:1 and group chats with activity in the last `brief.lookback_hours`.
- Channel messages that @mention the user or their team, and new posts in `channels_to_watch`.
- Meeting chats and, where available, recaps or transcripts for meetings that ended in the window.

## Signal
1. Same chat rules as `slack.md` *Signal* (VIP, unanswered question, decisions, commitments, incidents).
2. Meeting transcripts and recaps: apply the system prompt's meeting-notes rule (commitments, decisions, open questions, VIP mentions). Skip this if `granola` is enabled and already covered the same meeting.

## Noise
Same as `slack.md` *Noise*, plus "X joined the team" notices and Planner or Forms bot posts already covered elsewhere.

## Maps to
`items[]` with `id: teams:<chatOrChannelId>:<messageId>`.

## Activity (for standup)
Messages the user posted in the standup period that made a decision, delivered something, or unblocked someone; meetings the user attended whose recap shows a decision or an action owned by the user. Kinds: `messages`, `meetings`.

## Settings
`channels_to_watch` (list of `Team / Channel`), `ignore_chats` (list).

## Setup questions
- Which Teams channels should I watch for decisions?

## Fallback
`status: failed` with the error. Teams access may be blocked by the tenant admin; say so in the note when the error indicates it.
