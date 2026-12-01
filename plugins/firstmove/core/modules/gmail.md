---
module: gmail
category: email
claude_connector: "Gmail"
codex_mcp: google-workspace
---

# Gmail

Who is waiting on the user, and what arrived that changes today.

## Fetch
- Threads in Inbox with activity in the last `brief.lookback_hours` (default 24). Search example: `in:inbox newer_than:1d -category:promotions -category:social`.
- Starred or important threads with no reply from the user in 7 days.
- For each thread: sender, recipients, subject, last message snippet, whether the user's address is in To or Cc, and whether the user replied last.

## Signal
1. A VIP wrote, and the user has not replied: `needs_response`, `vip: true`.
2. A direct question or request to the user in To (not Cc) with no reply: `needs_response`, with `waiting_since`.
3. A deadline, date, or commitment stated in the thread: `must_do` or memory *Active Commitments* / *Owed To Me*.
4. Replies on threads listed in memory *Watched Threads*.
5. Calendar changes or cancellations sent by email (merge with the calendar item).

## Noise
Newsletters, receipts, notifications from tools covered by other modules (Jira, GitHub, HubSpot, Slack digests), automated alerts, threads where the user replied last and nobody answered.

## Maps to
`items[]` in `needs_response`, `must_do`, or `docs`, with `id: gmail:<threadId>`. Offers are drafts ("Draft a reply that ..."), never sends.

## Activity (for standup)
Emails the user sent in the standup period (`in:sent after:<from> before:<to>`) that delivered something or made a decision. Skip scheduling chatter and one-line acknowledgements. Kind: `messages`.

## Settings
`labels_to_watch` (default none), `ignore_senders` (list of addresses or domains).

## Setup questions
- Any senders or domains to always ignore?
- Any labels you use for "waiting on me"?

## Fallback
`status: failed` with the error; keep *Needs My Response* from other modules.
