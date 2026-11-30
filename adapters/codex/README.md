# Running with OpenAI Codex

Codex uses the same skills (`SKILL.md` format), the same core prompt, and the same `brief.json` as Claude. Only the connections and scheduling differ.

## 1. Install the skills
```bash
./scripts/install-codex.sh            # links skills into ./.agents/skills (repo scope)
./scripts/install-codex.sh --user     # or into ~/.agents/skills (all repos)
```
Codex also reads `AGENTS.md` at the repo root automatically when you run it in this folder.

## 2. Connect your tools
Copy the blocks you need from `config.example.toml` into `~/.codex/config.toml`, then for OAuth servers run:
```bash
codex mcp login atlassian
codex mcp login slack
codex mcp list            # check they are enabled
```
Microsoft 365 and Google Workspace use community MCP servers (Claude's own connectors are not available to Codex). Read the server's code and grant only read scopes.

## 3. Set up
```bash
cd ai-chief-of-staff
codex "Run the setup skill"
```

## 4. Schedule the brief
Pick one:
- **Codex app automations / scheduled tasks**, if your Codex version has them: create a weekday automation in this folder with the prompt `Run the daily-brief skill`.
- **cron (macOS/Linux)**, using non-interactive mode:
  ```cron
  45 6 * * 1-5  cd ~/ai-chief-of-staff && codex exec "Run the daily-brief skill" >> workspace/cron.log 2>&1
  ```
  Check `codex exec --help` for your version's approval and sandbox flags: the run needs network access for the MCP servers and write access to `workspace/`.
- **Windows Task Scheduler**: run `codex exec "Run the daily-brief skill"` with the repo as the start-in folder.

## 5. View the brief
Codex has no installable app, so use one of:
- `delivery.primary: slack | teams | email` in config.
- Open the dashboard locally: `python3 scripts/serve_app.py`, then visit http://localhost:8765. It loads `workspace/briefs/latest.json`.
