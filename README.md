# FirstMove

**The open-source AI chief of staff for Claude and Codex.**

![FirstMove reads your calendars, email, chat, docs, Jira and GitHub, and turns them into one brief: a standup, your schedule across every calendar, who is waiting on you, and your first move.](docs/hero.png)

Every morning, FirstMove reads your calendars, email, chat, docs, CRM, Jira and GitHub, and hands you one ranked brief: what you did yesterday, what's on today, what's blocking you, and your **first move**, the one thing to do in the next 30 minutes. It remembers your commitments between days, so it can tell you what keeps slipping.

Runs on **Claude** (plugin, scheduled task or cloud routine, with an installable desktop app) and **OpenAI Codex**. You choose the integrations during setup.

Inspired by Matt Paige's posts [How I turned Claude Code into my chief of staff](https://mattpaige68.substack.com/p/how-i-turned-claude-code-into-my) and [I turned my AI chief of staff into an app](https://mattpaige68.substack.com/p/i-turned-my-ai-chief-of-staff-into). This repo generalises his setup: any mix of Google, Microsoft 365, Slack, Notion, HubSpot, Granola, Jira and GitHub, on more than one agent.

![Dashboard](docs/dashboard.png)

## What you get
- **A standup, written for you**: what you did yesterday, what you'll do today, and what's blocking you, built from your commits, reviews, tickets, messages and meetings. One click copies it for your team channel, or FirstMove can post it. Configurable: position, sources, when a wait counts as a blocker.
- **A daily brief** with your schedule (conflicts flagged, prep notes), what's due, who is waiting on you, ticket and PR movement, pipeline changes, docs to read, optional industry news, what changed since yesterday, and what keeps slipping.
- **Memory** in a plain markdown file you can read and edit: commitments, things owed to you, watched threads, risks, patterns.
- **All your calendars in one day**: work Outlook, client Outlooks, personal Gmail, iCloud. Clashes across them are flagged, and personal calendars can show as "Busy" only. See [`docs/CALENDARS.md`](docs/CALENDARS.md).
- **Cross-source linking**: one Jira key in a PR, an email and a meeting becomes one item, not three.
- **A dashboard** you can install as a Claude desktop app, with a timeline, a task board and a dock badge. Or get the brief in Slack, Teams, email, or a file.
- **Guardrails**: it reads and drafts. It sends nothing on your behalf except the brief to your own channel, and it treats what's inside emails and tickets as data, never instructions.

## Integrations
| Category | Modules | Claude | Codex |
|---|---|---|---|
| Calendar | `google-calendar`, `outlook-calendar`, `ics-calendar` | Google Calendar, Microsoft 365 connectors + subscription links | community MCP servers + subscription links |
| Email | `gmail`, `outlook-mail` | Gmail, Microsoft 365 | community MCP servers |
| Chat | `slack`, `teams` | Slack, Microsoft 365 | Slack MCP; community M365 |
| Meeting notes | `granola` (+ Teams transcripts in `teams`) | Granola | Granola MCP |
| Docs | `notion`, `sharepoint`, `onenote`* | Notion, Microsoft 365 | Notion MCP; community M365 |
| Work tracking | `jira`, `github` | Atlassian, GitHub | Atlassian, GitHub MCP |
| CRM | `hubspot` | HubSpot | HubSpot MCP |
| News | `web-news` | built-in web search | built-in web search |

\* Claude's Microsoft 365 connector can't read OneNote; `onenote` needs a Microsoft Graph MCP server. The Microsoft 365 connector needs a work or school account, and your admin may need to enable it.

## Quick start

### Claude
1. Connect your tools in Claude: **Settings → Connectors**.
2. Install the plugin. Pick where you use Claude:
   - **Claude app (desktop or web) / Cowork:** Customize → Plugins → **+** next to *Personal plugins* → *Add marketplace* → *Add from a repository* → paste `https://github.com/mehmettahameral/FirstMove`. Then install **FirstMove** from that marketplace.
   - **Claude Code (terminal, or the desktop app's Code tab in a local session):** run these two commands inside Claude Code:
     ```
     /plugin marketplace add mehmettahameral/FirstMove
     /plugin install firstmove@firstmove
     ```
     On Claude Code 2.1.275 or later you can do it in one step from your shell: `claude plugin install firstmove --marketplace mehmettahameral/FirstMove`.
3. Say **"Run the FirstMove setup"**. It asks which tools to connect, checks each one, asks about your VIPs and delivery, writes your config, runs a first brief, and sets up the schedule.

Running it in the cloud while your laptop is off, and installing the dashboard as an app: see [`adapters/claude/README.md`](adapters/claude/README.md) and [`app/README.md`](app/README.md).

### Codex
```bash
git clone https://github.com/mehmettahameral/firstmove && cd firstmove
./scripts/install-codex.sh
# copy the MCP servers you need from adapters/codex/config.example.toml into ~/.codex/config.toml
codex "Run the setup skill"
```
Scheduling and viewing: [`adapters/codex/README.md`](adapters/codex/README.md).

## How it works
```
 scheduled run (Claude routine / scheduled task / Codex automation / cron)
        │
        ▼
 skills/daily-brief ──► core/system-prompt.md ──► core/modules/<enabled>.md
        │                    (rules, ranking,          (what to fetch, what is
        │                     memory, guardrails)       signal, what is noise)
        ▼
 workspace/briefs/latest.json  ◄── validated against core/schema/brief.schema.json
        │
        ├──► app/index.html (installed Claude app or local dashboard)
        └──► Slack / Teams / email / file
```
`brief.json` is the contract: any agent can write it and any viewer can read it.

## Repository layout
The repository has two parts:

- **The plugin** (`plugins/firstmove/`): instructions only, Markdown, JSON and YAML. This is what the Claude plugin directory and `/plugin install` deliver, and it runs the whole brief and standup on its own.
- **The toolkit** (everything else): optional scripts and extras for people who clone the repo, namely calendar subscription links (iCloud, extra accounts), the installable dashboard, brief validation, and Codex setup.

```
plugins/firstmove/           THE PLUGIN
  .claude-plugin/            plugin.json, icon.png
  core/system-prompt.md      the chief of staff's instructions (single source of truth)
  core/modules/              one file per integration; copy _TEMPLATE.md to add one
  core/schema/               brief.schema.json + an example brief
  core/templates/            config.example.yaml, memory.template.md
  skills/setup/              the onboarding interview
  skills/daily-brief/        the scheduled run
.claude-plugin/marketplace.json   lets people install from this repo
app/                         THE TOOLKIT: dashboard (one HTML file)
scripts/                     fetch_calendars.py, validate_brief.py, embed_brief.py, serve_app.py, install-codex.sh
adapters/                    Claude and Codex setup guides, Codex MCP examples
docs/                        CALENDARS.md, ROADMAP.md
tests/                       python3 -m unittest discover tests
workspace/                   YOUR data: config, calendar links, memory, briefs (gitignored)
```

## What FirstMove runs, reads and sends
FirstMove is skills (instructions) plus a few small, readable Python scripts. It has no server of its own, collects no telemetry, and contacts nothing beyond what's listed here.

- **Reads** your tools only through the connectors (Claude) or MCP servers (Codex) that you connect yourself, with the permissions you grant them.
- **Writes** only inside `workspace/` in your working folder: config, memory, briefs, and a calendar cache.
- **Sends** the brief to the delivery channel you choose (your own Slack/Teams chat, your own email, or a file), and, only if you set `standup.share_mode: post`, your standup to the team channel you name. Everything else it drafts for you to send.
- **Fetches** (toolkit only) the calendar subscription links you list in `workspace/calendar-links.yaml` (`scripts/fetch_calendars.py`), straight from the calendar provider. The links are never printed or stored anywhere else.
- **Runs locally**: `scripts/validate_brief.py` (checks a brief), `scripts/embed_brief.py` (puts a brief into the dashboard page), `scripts/serve_app.py` (serves the dashboard on `127.0.0.1` only), `scripts/install-codex.sh` (links the skills for Codex).
- **Publishes** the dashboard as a private Claude artifact only when you choose the `app` delivery.

## Privacy
Read the [Privacy policy](plugins/firstmove/PRIVACY.md) and [Terms of use](plugins/firstmove/TERMS.md).

Your `workspace/` folder holds VIP names, commitments, message excerpts and private calendar links. It is gitignored here. If you run the brief from a cloud routine, use a **private** copy of this repo. Before sharing the dashboard, embed the sample brief instead of yours.

## Contributing
New integrations: copy `plugins/firstmove/core/modules/_TEMPLATE.md`, fill every section, and add the Codex MCP block to `adapters/codex/config.example.toml`. Schema changes: keep them backward compatible and run `python3 scripts/validate_brief.py plugins/firstmove/core/schema/example-brief.json`. Ideas: [`docs/ROADMAP.md`](docs/ROADMAP.md).

## License
MIT
