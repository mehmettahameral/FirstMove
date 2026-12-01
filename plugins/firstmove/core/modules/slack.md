---
module: slack
category: chat
claude_connector: "Slack"
codex_mcp: slack
---

# Slack

Mentions, unanswered DMs, and decisions made in channels the user cares about.

## Fetch
- DMs and group DMs with activity in the last `brief.lookback_hours`.
- Messages that @mention the user or a user group they belong to.
- New messages in `channels_to_watch`, and threads the user posted in.

## Signal
1. A DM or mention from a VIP with no reply from the user.
2. A direct question to the user unanswered for 4+ working hours: `needs_response` with `waiting_since`.
3. A decision ("we're going with", "agreed", "decided", "approved") in a watched channel: *Changed Since Yesterday* with a link.
4. A commitment the user made ("I'll send it tomorrow"): memory *Active Commitments*.
5. Incident or outage messages in watched channels: `must_do`, `priority: high`.

## Noise
Bot posts already covered by another module, social channels, emoji-only replies, threads the user has already answered last.

## Maps to
`items[]` with `id: slack:<channelId>:<ts>`. Link with the message permalink.

## Activity (for standup)
Messages the user posted in the standup period that made a decision, delivered something, or unblocked someone (`from:@me after:<from> before:<to>`). Kind: `messages`.

## Settings
`channels_to_watch` (list), `ignore_channels` (list).

## Setup questions
- Which channels should I watch for decisions?
- Which channels should I ignore completely?

## Fallback
`status: failed` with the error.
