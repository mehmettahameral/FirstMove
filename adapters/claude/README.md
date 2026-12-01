# Running with Claude

There are two ways to run it. Both use the same skills.

## Option A: Claude app (desktop or web) with the plugin
1. Connect your tools in **Settings → Connectors**: Google Calendar, Gmail, Slack, Notion, HubSpot, Granola, Microsoft 365, Atlassian, GitHub, as needed. Microsoft 365 needs a work or school account, and your admin may need to enable it.
2. Install the plugin. In the Claude app: Customize → Plugins → **+** → *Add marketplace* → *Add from a repository* → `https://github.com/mehmettahameral/FirstMove`. In Claude Code: `/plugin marketplace add mehmettahameral/FirstMove`, then `/plugin install firstmove@firstmove`.
3. In a chat or project with a folder you can keep (your `workspace/`), say **"Run the FirstMove setup"**.
4. Let the setup skill create the scheduled task. If it can't, create one yourself: weekdays at your chosen time, prompt `Run the daily-brief skill`.

## Option B: Claude Code routine in the cloud (Matt Paige's original approach)
Use this when you want the brief to run while your computer is off.

1. Make a **private** copy of this repo (fork it, then make the fork private, or use "Use this template" → Private).
2. In your private copy, remove `workspace/` from `.gitignore` so the routine can read your config and keep memory between runs.
3. Run the setup locally once (`claude` in the repo → "Run the setup skill"), then commit `workspace/config.yaml` and `workspace/memory.md`.
4. Create a routine on that repo: weekdays, at your time, prompt:
   ```
   Run the daily-brief skill. Commit workspace/ changes with message "brief: <date>".
   ```
5. Turn on the connectors the routine needs, with the narrowest permissions (read access; approval required for any write).

Never commit `workspace/` to a public repository: it holds your VIPs, commitments, and message excerpts.

## The installed dashboard app
See `app/README.md`.
