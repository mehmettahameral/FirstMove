---
module: outlook-mail
category: email
claude_connector: "Microsoft 365"
codex_mcp: ms365
---

# Outlook Mail

Who is waiting on the user in Outlook.

## Fetch
- Inbox messages received in the last `brief.lookback_hours`, plus flagged messages with no reply from the user in 7 days.
- Focused Inbox only, when the user has it turned on.
- For each conversation: sender, To/Cc, subject, preview, flag status, whether the user replied last.

## Signal
Same rules as `gmail.md` *Signal*. Outlook flags count as "starred".

## Noise
Same as `gmail.md` *Noise*, plus Microsoft 365 system notices (SharePoint share notifications are handled by `sharepoint`, Teams digests by `teams`).

## Maps to
`items[]` with `id: outlook:<conversationId>`. Offers are drafts saved in Outlook Drafts only when the user asks.

## Activity (for standup)
Emails the user sent in the standup period (Sent Items) that delivered something or made a decision. Skip scheduling chatter and one-line acknowledgements. Kind: `messages`.

## Settings
`ignore_senders` (list), `folders_to_watch` (list, default Inbox).

## Setup questions
- Any senders or domains to always ignore?

## Fallback
`status: failed` with the error.
