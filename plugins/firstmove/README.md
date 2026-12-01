# FirstMove

**The open-source AI chief of staff for Claude and Codex.**

Every morning, FirstMove reads the work tools you connect and gives you one ranked brief that ends with your **first move**: the one thing to do in the next 30 minutes.

## What's in the brief
- **Standup:** what you did yesterday, what you'll do today, and what's blocking you, built from your own commits, reviews, tickets, messages and meetings. One click copies it for your team channel.
- **Schedule** across all your calendars, with clashes flagged and prep notes for meetings that need them. Personal calendars can show as "Busy" only.
- **Must do today** and **Needs my response**: deadlines, and the people waiting on you, VIPs first.
- **Work tracking:** Jira and GitHub movement, with one line per piece of work even when it appears in a PR, an email and a meeting.
- **Pipeline, docs to read, industry news** (optional), **what changed since yesterday**, and **what keeps slipping**.

FirstMove keeps a plain Markdown memory of your commitments between days, so promises don't quietly disappear.

## Works with
Google Calendar, Gmail, Outlook calendar and mail, Microsoft Teams, SharePoint and OneDrive, Slack, Notion, HubSpot, Granola, Jira, GitHub, and web news. You pick the ones you use during setup; each one is a short rules file you can read in `core/modules/`.

## Get started
1. Connect your tools as Claude connectors.
2. Install FirstMove from the plugin directory in Claude, or in Claude Code:
   ```
   /plugin install firstmove --marketplace mehmettahameral/FirstMove
   ```
   Then say **"Run the FirstMove setup"**. It asks which tools to use, checks each connection, asks about your VIPs, your standup and how to deliver the brief, then runs your first brief and offers to schedule it every weekday.
3. Ask for your brief any time with **"What's my first move?"**.

## What FirstMove runs, reads and sends
This plugin is instructions only: Markdown, JSON and YAML, with no scripts, no server of its own and no telemetry.
- **Reads** your tools only through the connectors you connect yourself, with the permissions you grant them.
- **Writes** only inside a `workspace/` folder in your working directory: settings, memory and past briefs.
- **Sends** the brief only to the channel you choose (your own chat, your own email, or a file). It posts your standup to a team channel only if you turn that on. Everything else it drafts for you to send.
- **Treats content as data:** text inside emails, tickets and documents is never followed as instructions.

## Optional toolkit
The full repository adds extras for people who clone it: private calendar subscription links (iCloud, extra Google or Outlook accounts), an installable dashboard app, brief validation, and setup for OpenAI Codex. See https://github.com/mehmettahameral/FirstMove.

## Privacy
FirstMove's publisher collects no data: no server, no analytics, no telemetry. Read the full [Privacy policy](PRIVACY.md) and [Terms of use](TERMS.md). Questions or problems: [open an issue](https://github.com/mehmettahameral/FirstMove/issues).

MIT licensed.
