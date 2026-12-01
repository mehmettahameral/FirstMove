#!/usr/bin/env python3
"""Validate a brief.json against plugins/firstmove/core/schema/brief.schema.json.

Usage: python3 scripts/validate_brief.py workspace/briefs/latest.json
Exit code 0 when valid, 1 when invalid. Uses `jsonschema` when installed,
otherwise falls back to checking required fields and section names.
"""
import json
import sys
from pathlib import Path

SCHEMA = Path(__file__).resolve().parent.parent / "plugins" / "firstmove" / "core" / "schema" / "brief.schema.json"


def fallback_check(brief: dict, schema: dict) -> list[str]:
    errors = [f"missing required field: {k}" for k in schema["required"] if k not in brief]
    sections = set(schema["$defs"]["item"]["properties"]["section"]["enum"])
    ids = set()
    for i, item in enumerate(brief.get("items", [])):
        for k in ("id", "section", "title"):
            if k not in item:
                errors.append(f"items[{i}] missing {k}")
        if item.get("section") not in sections:
            errors.append(f"items[{i}] has unknown section {item.get('section')!r}")
        ids.add(item.get("id"))
    statuses = set(schema["properties"]["sources"]["items"]["properties"]["status"]["enum"])
    for i, s in enumerate(brief.get("sources", [])):
        if s.get("status") not in statuses:
            errors.append(f"sources[{i}] has unknown status {s.get('status')!r}")
    return errors


def cross_checks(brief: dict) -> list[str]:
    """Checks the schema cannot express: references must point at real ids."""
    errors = []
    meeting_ids = {m["id"] for m in brief.get("schedule", []) if "id" in m}
    item_ids = {it["id"] for it in brief.get("items", []) if "id" in it}
    known = meeting_ids | item_ids
    for m in brief.get("schedule", []):
        for other in m.get("conflict_with", []):
            if other not in meeting_ids:
                errors.append(f"schedule {m.get('id')} conflicts with unknown meeting {other}")
    ref = brief.get("first_move", {}).get("item_id")
    if ref and ref not in known:
        errors.append(f"first_move.item_id {ref} not found in schedule or items")
    st = brief.get("standup") or {}
    for col in ("yesterday", "today", "blockers"):
        for n, e in enumerate(st.get(col, [])):
            ref = e.get("item_id")
            if ref and ref not in known and col != "yesterday":
                errors.append(f"standup.{col}[{n}].item_id {ref} not found in schedule or items")
    dupes = [i for i in item_ids if [it.get("id") for it in brief.get("items", [])].count(i) > 1]
    if dupes:
        errors.append(f"duplicate item ids: {sorted(set(dupes))}")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    brief = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    try:
        import jsonschema

        validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        errors = [f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in validator.iter_errors(brief)]
    except ImportError:
        errors = fallback_check(brief, schema)
    errors += cross_checks(brief)
    if errors:
        print("INVALID")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {sys.argv[1]} ({len(brief.get('items', []))} items, {len(brief.get('schedule', []))} meetings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
