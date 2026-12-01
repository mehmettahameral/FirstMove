# FirstMove privacy policy

Last updated: 1 December 2026

FirstMove is an open-source plugin, published by Mehmet Taha Meral, that runs inside your own Claude (or Codex) account. This policy explains what data it touches and where that data goes.

## The short version
- The publisher of FirstMove **does not collect, receive, or store any of your data**. FirstMove has no server, no analytics, and no telemetry.
- FirstMove reads your work tools only through the connectors you connect yourself, and only while it runs inside your Claude or Codex session.
- What it saves stays in a `workspace/` folder in your own working directory, which you control and can delete at any time.

## What FirstMove reads
When you run it, FirstMove reads from the tools you connect and enable during setup: for example calendar events, emails, chat messages, documents, tickets, pull requests, and CRM records. This can include personal data such as names, email addresses, meeting titles, and message excerpts. It reads only what your connectors already let Claude or Codex see, with the permissions you granted them.

## What FirstMove stores, and where
FirstMove writes these files to `workspace/` in your working directory:
- `config.yaml`: your settings, including the names and email addresses of people you mark as VIPs.
- `memory.md`: commitments, people owed a reply, watched threads, and similar notes, carried between days.
- `briefs/`: past briefs, which can include names, meeting details, and short message excerpts.

These files never leave your machine or account unless you move them. Delete the `workspace/` folder to remove everything FirstMove has stored. FirstMove keeps memory entries no longer than 30 days unless they are still active.

## What FirstMove sends
- **Your brief** goes only to the delivery channel you choose during setup: a chat with yourself, your own email address, a file, or (with the optional toolkit) a private Claude artifact.
- **Your standup** goes to a team channel only if you turn that on, and only the standup text, with VIP labels, deal values, and personal calendars left out.
- **Web news** (optional) uses Claude's built-in web search with the topics you choose. No personal data is included in those searches.
- Anything else, such as replies to emails or messages, is drafted for you and sent only if you send it.

## Services involved
FirstMove runs on Claude (by Anthropic) or Codex (by OpenAI), and reads data through connectors to services such as Microsoft 365, Google Workspace, Slack, Notion, HubSpot, Granola, Atlassian, and GitHub. Those providers process your data under their own privacy policies and your agreements with them. FirstMove adds no other recipients.

## Sensitive information
FirstMove is instructed to refer to sensitive content (salary, HR, health, legal, or customers' personal data) by pointer, such as "HR thread from Priya, needs reply", rather than copying it into briefs or memory.

## Children
FirstMove is a workplace tool and is not intended for anyone under 18.

## Changes and contact
Changes to this policy are published in this file in the FirstMove repository, with the date at the top updated. Questions or concerns: open an issue at https://github.com/mehmettahameral/FirstMove/issues.
