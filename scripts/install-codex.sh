#!/usr/bin/env bash
# Link this repo's skills where Codex looks for them.
#   ./scripts/install-codex.sh          -> ./.agents/skills  (this repo only)
#   ./scripts/install-codex.sh --user   -> ~/.agents/skills  (every repo)
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
if [[ "${1:-}" == "--user" ]]; then
  target="$HOME/.agents/skills"
else
  target="$repo_root/.agents/skills"
fi

mkdir -p "$target"
for skill in "$repo_root"/plugins/firstmove/skills/*/; do
  name="$(basename "$skill")"
  link="$target/firstmove-$name"
  if [[ -e "$link" && ! -L "$link" ]]; then
    echo "skip: $link exists and is not a link" >&2
    continue
  fi
  ln -sfn "$skill" "$link"
  echo "linked $link -> $skill"
done

echo
echo "Next: copy the MCP blocks you need from adapters/codex/config.example.toml into ~/.codex/config.toml"
echo "Then run: codex \"Run the setup skill\""
