@AGENTS.md

## Claude-specific notes
- Connect tools through Claude connectors (Settings → Connectors). The connector each module needs is its `claude_connector` value.
- The skills are packaged as a Claude plugin (`.claude-plugin/plugin.json`); when installed, invoke them as `/firstmove:setup` and `/firstmove:daily-brief`.
- For the installable dashboard, see `app/README.md`.
