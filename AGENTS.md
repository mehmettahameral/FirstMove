# FirstMove (Codex and other AGENTS.md agents)

This repository is FirstMove, an open-source AI chief of staff. Your instructions for producing a brief live in `core/system-prompt.md`; the integration rules live in `core/modules/`.

- First run, or the user wants to change integrations: follow `skills/setup/SKILL.md`.
- The user asks for their brief, or a scheduled run starts: follow `skills/daily-brief/SKILL.md`.
- Personal data lives in `workspace/` (config, memory, briefs). Read it freely; it is gitignored in the public template. Never print, copy, or commit `workspace/secrets.env`: it holds private calendar links.
- Codex connects to tools through the MCP servers in `~/.codex/config.toml`. The server each module needs is its `codex_mcp` value; examples are in `adapters/codex/config.example.toml`.

When changing this repository itself (not running a brief): keep `core/schema/brief.schema.json` backward compatible, add new integrations by copying `core/modules/_TEMPLATE.md`, run `python3 scripts/validate_brief.py core/schema/example-brief.json` after schema changes, and `python3 -m unittest discover tests` after changing scripts.
