# FirstMove (Codex and other AGENTS.md agents)

This repository is FirstMove, an open-source AI chief of staff. Your instructions for producing a brief live in `plugins/firstmove/core/system-prompt.md`; the integration rules live in `plugins/firstmove/core/modules/`. The rest of the repository (scripts, dashboard app, Codex and Claude guides) is the optional **toolkit** that prompt describes.

- First run, or the user wants to change integrations: follow `plugins/firstmove/skills/setup/SKILL.md`.
- The user asks for their brief, or a scheduled run starts: follow `plugins/firstmove/skills/daily-brief/SKILL.md`.
- Personal data lives in `workspace/` (config, memory, briefs). Read it freely; it is gitignored in the public template. Never print, copy, or commit `workspace/calendar-links.yaml`: it holds private calendar links.
- Codex connects to tools through the MCP servers in `~/.codex/config.toml`. `adapters/codex/config.example.toml` lists the server for each module (`# modules:` comment on each block). In `workspace/config.yaml`, calendars read through those servers use `via: connector`.
- The plugin folder never names MCP servers or tells anyone to add one: the Claude plugin directory refuses plugin text that adds an undeclared server. Keep all server setup in `adapters/`.

When changing this repository itself (not running a brief): keep `plugins/firstmove/core/schema/brief.schema.json` backward compatible, add new integrations by copying `plugins/firstmove/core/modules/_TEMPLATE.md`, run `python3 scripts/validate_brief.py plugins/firstmove/core/schema/example-brief.json` after schema changes, and `python3 -m unittest discover tests` after changing scripts.

The plugin folder `plugins/firstmove/` is what the Claude plugin directory receives. It may hold only Markdown, JSON, YAML, the icon PNG, and the licence: no scripts, HTML, TOML, `CLAUDE.md` or `AGENTS.md`. `tests/test_plugin_folder.py` enforces this.
