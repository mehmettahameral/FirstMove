# The dashboard app

`index.html` is a single self-contained page that renders any `brief.json`: headline, First Move, a standup (Yesterday / Today / Blockers, with a Copy standup button), a day timeline that flags overlapping meetings, ranked lists, what changed, what keeps slipping, and a drag-and-drop task board. The open-task count shows in the tab title and, when installed, as the app's dock badge.

It finds a brief in this order:
1. **Embedded data** between `/*BRIEF-START*/` and `/*BRIEF-END*/` (the Claude app path).
2. **`/workspace/briefs/latest.json`** when served over http (the local path: `python3 scripts/serve_app.py`).
3. **Briefs saved in this browser** from earlier days (last 14).
4. The built-in **sample**, with a notice. You can also load any `brief.json` with the file picker.

Task-board positions and "Mark done" are kept in this browser's local storage, per day.

## Install it as a Claude app
Requires a recent Claude desktop app (Mac or Windows). "Install as app" is in beta.

1. Run the brief once, then embed it:
   ```bash
   python3 scripts/embed_brief.py workspace/briefs/latest.json
   ```
2. In Claude, ask: *"Publish app/index.html as an artifact"* (or upload the file and ask Claude to publish it).
3. Use it for a day or two. Then open the artifact's menu and choose **Install as app**.
4. Grant only the permissions you need. Notifications is a sensible first one.
5. Put the artifact's link in `delivery.app_artifact` in `workspace/config.yaml` and set `delivery.primary: app`.

Each morning, the `daily-brief` skill embeds the new brief (with `--history 7 workspace/briefs/` for the day strip) and republishes the same artifact. Edits to the artifact flow through to the installed app.

**Before sharing the app with anyone:** the embedded brief contains your meetings, names, and message excerpts. Share a copy embedded with the sample instead (`python3 scripts/embed_brief.py plugins/firstmove/core/schema/example-brief.json --sample -o shared.html`).

## Customising
Everything is in one file: CSS variables at the top (colours, fonts, dark mode), then the renderer. The page only reads the fields defined in `plugins/firstmove/core/schema/brief.schema.json`, so any agent that writes a valid brief works with it.
