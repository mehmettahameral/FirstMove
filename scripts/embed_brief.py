#!/usr/bin/env python3
"""Embed one or more briefs into app/index.html (the Claude app delivery path).

Usage:
  python3 scripts/embed_brief.py workspace/briefs/latest.json            # writes app/index.html in place
  python3 scripts/embed_brief.py --history 7 workspace/briefs/ -o out.html  # last 7 days from a folder

The app reads the JSON between /*BRIEF-START*/ and /*BRIEF-END*/. After embedding,
republish the page as your Claude artifact; the installed app updates with it.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app" / "index.html"
PATTERN = re.compile(r"/\*BRIEF-START\*/.*?/\*BRIEF-END\*/", re.S)


def load(src: Path, history: int):
    if src.is_dir():
        files = sorted(p for p in src.glob("????-??-??.json"))[-history:]
        return {"history": [json.loads(p.read_text(encoding="utf-8")) for p in files]}
    return json.loads(src.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", type=Path, help="brief.json file, or a briefs folder with --history")
    ap.add_argument("--history", type=int, default=7)
    ap.add_argument("-o", "--out", type=Path, default=APP)
    ap.add_argument("--sample", action="store_true", help="mark the embedded brief as sample data")
    args = ap.parse_args()

    data = load(args.source, args.history)
    if args.sample and "history" not in data:
        data = {**data, "agent": "sample"}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = APP.read_text(encoding="utf-8")
    if not PATTERN.search(html):
        raise SystemExit("BRIEF markers not found in app/index.html")
    html = PATTERN.sub(lambda _: f"/*BRIEF-START*/{payload}/*BRIEF-END*/", html, count=1)
    args.out.write_text(html, encoding="utf-8")
    print(f"embedded into {args.out}")


if __name__ == "__main__":
    main()
