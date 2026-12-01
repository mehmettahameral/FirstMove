"""Keeps plugins/firstmove/ acceptable to the Claude plugin directory for an unverified publisher.

The directory accepts only Markdown, text, JSON, YAML and images from organisations that
aren't Verified, so anything executable lives in the toolkit at the repository root.
Run: python3 -m unittest discover tests
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "firstmove"

ALLOWED_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".png"}
ALLOWED_NAMES = {"LICENSE", ".gitignore"}
FORBIDDEN_NAMES = {"claude.md", "claude.local.md", "agents.md", ".mcp.json", "hooks.json", ".ds_store", "thumbs.db"}
# Download-and-run commands, and reading credentials from the user's environment.
# Plugin text must not tell anyone to add an MCP server the plugin doesn't declare.
SERVER_TEXT = re.compile(r"(?i)\bmcp\b|codex_mcp|config\.toml|custom connector|graph api")
RISKY_TEXT = re.compile(r"\b(npx|uvx|bunx|pipx run|pip install|npm install|git clone|curl |wget )|\$\{?[A-Z][A-Z0-9_]{2,}\}?|os\.environ|process\.env")


def plugin_files():
    return [p for p in PLUGIN.rglob("*") if p.is_file()]


class PluginFolder(unittest.TestCase):
    def test_only_allowed_file_types(self):
        bad = [str(p.relative_to(PLUGIN)) for p in plugin_files()
               if p.name not in ALLOWED_NAMES and p.suffix.lower() not in ALLOWED_SUFFIXES]
        self.assertEqual(bad, [], "move these to the toolkit at the repo root")

    def test_no_agent_context_or_component_files(self):
        bad = [str(p.relative_to(PLUGIN)) for p in plugin_files() if p.name.lower() in FORBIDDEN_NAMES]
        self.assertEqual(bad, [])

    def test_text_files_are_clean(self):
        problems = []
        for p in plugin_files():
            if p.suffix.lower() == ".png":
                continue
            raw = p.read_bytes()
            rel = p.relative_to(PLUGIN)
            if b"\x00" in raw:
                problems.append(f"{rel}: NUL byte")
            text = raw.decode("utf-8")  # raises if not UTF-8
            if text.startswith("#!"):
                problems.append(f"{rel}: starts with #!")
            if len(raw) > 256 * 1024:
                problems.append(f"{rel}: over 256 KiB")
            for m in SERVER_TEXT.finditer(text):
                problems.append(f"{rel}: server setup text '{m.group(0)}'")
            for m in RISKY_TEXT.finditer(text):
                problems.append(f"{rel}: '{m.group(0)}'")
            if re.search(r"`[^`\n]*\.(png|jpe?g|gif|webp)`", text):
                problems.append(f"{rel}: image path in backticks")
        self.assertEqual(problems, [])

    def test_manifest_readme_license(self):
        manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
        self.assertRegex(manifest["name"], r"^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$")
        for key in ("description", "version", "author", "license"):
            self.assertIn(key, manifest)
        self.assertNotIn("icon", manifest, "the directory finds .claude-plugin/icon.png on its own")
        self.assertTrue((PLUGIN / ".claude-plugin" / "icon.png").exists())
        self.assertTrue((PLUGIN / "LICENSE").exists())
        readme = (PLUGIN / "README.md").read_text()
        prose = re.sub(r"```.*?```", "", readme, flags=re.S)
        self.assertGreaterEqual(len(prose.split()), 40)

    def test_skills_have_front_matter(self):
        for skill in (PLUGIN / "skills").glob("*/SKILL.md"):
            head = skill.read_text().split("---")[1]
            self.assertRegex(head, r"(?m)^name: \S+")
            self.assertRegex(head, r"(?m)^description: .{20,}")

    def test_marketplace_points_at_plugin(self):
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
        self.assertEqual(market["plugins"][0]["source"], "./plugins/firstmove")
        self.assertFalse((ROOT / ".claude-plugin" / "plugin.json").exists(), "repo root must not be a plugin")


if __name__ == "__main__":
    unittest.main()
