#!/usr/bin/env python3
"""Fetch calendar subscription links (.ics) and write today's events as JSON.

Covers iCloud, extra Google accounts, other companies' Outlook calendars, and any
other calendar with an iCal link. Reads every `calendars` entry with `via: ics`
from workspace/config.yaml; each link comes from workspace/secrets.env (or the
environment) under the variable named in `url_env`, or from a local `path`.

Usage:
  python3 scripts/fetch_calendars.py                    # today (+ brief.lookahead_days)
  python3 scripts/fetch_calendars.py --date 2026-12-01 --days 2
Output: workspace/cache/calendars.json, plus one status line per calendar.

Requires: python-dateutil and PyYAML (pip install python-dateutil pyyaml).
Links are secrets: this script never prints or stores them.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

try:
    from dateutil.rrule import rrulestr, rruleset
except ImportError:  # pragma: no cover
    sys.exit("Missing python-dateutil. Install it with: pip install python-dateutil")

WINDOWS_TZ = {
    "GMT Standard Time": "Europe/London", "Greenwich Standard Time": "Atlantic/Reykjavik",
    "W. Europe Standard Time": "Europe/Berlin", "Romance Standard Time": "Europe/Paris",
    "Central Europe Standard Time": "Europe/Budapest", "Central European Standard Time": "Europe/Warsaw",
    "E. Europe Standard Time": "Europe/Chisinau", "FLE Standard Time": "Europe/Kyiv",
    "GTB Standard Time": "Europe/Bucharest", "Turkey Standard Time": "Europe/Istanbul",
    "Russian Standard Time": "Europe/Moscow", "Israel Standard Time": "Asia/Jerusalem",
    "Arabian Standard Time": "Asia/Dubai", "Arab Standard Time": "Asia/Riyadh",
    "India Standard Time": "Asia/Kolkata", "Singapore Standard Time": "Asia/Singapore",
    "China Standard Time": "Asia/Shanghai", "Tokyo Standard Time": "Asia/Tokyo",
    "AUS Eastern Standard Time": "Australia/Sydney", "New Zealand Standard Time": "Pacific/Auckland",
    "Eastern Standard Time": "America/New_York", "Central Standard Time": "America/Chicago",
    "Mountain Standard Time": "America/Denver", "Pacific Standard Time": "America/Los_Angeles",
    "E. South America Standard Time": "America/Sao_Paulo", "UTC": "UTC", "Coordinated Universal Time": "UTC",
}

ROOT = Path.cwd()


# ---------------------------------------------------------------- ICS parsing
def unfold(text: str) -> list[str]:
    lines: list[str] = []
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if raw[:1] in (" ", "\t") and lines:
            lines[-1] += raw[1:]
        elif raw:
            lines.append(raw)
    return lines


def split_prop(line: str) -> tuple[str, dict, str]:
    in_q, cut = False, None
    for i, ch in enumerate(line):
        if ch == '"':
            in_q = not in_q
        elif ch == ":" and not in_q:
            cut = i
            break
    if cut is None:
        return line.upper(), {}, ""
    head, value = line[:cut], line[cut + 1:]
    parts = head.split(";")
    params = {}
    for p in parts[1:]:
        if "=" in p:
            k, v = p.split("=", 1)
            params[k.upper()] = v.strip('"')
    return parts[0].upper(), params, value


def unescape(v: str) -> str:
    return re.sub(r"\\([\\;,nN])", lambda m: "\n" if m.group(1) in "nN" else m.group(1), v)


def parse_components(text: str) -> list[dict]:
    """Return VEVENTs as dicts of NAME -> list of (params, value)."""
    events, cur, depth_other = [], None, 0
    for line in unfold(text):
        name, params, value = split_prop(line)
        if name == "BEGIN":
            if value.upper() == "VEVENT" and cur is None:
                cur = {}
            elif cur is not None:
                depth_other += 1  # e.g. VALARM inside VEVENT
            continue
        if name == "END":
            if cur is not None and depth_other:
                depth_other -= 1
            elif cur is not None and value.upper() == "VEVENT":
                events.append(cur)
                cur = None
            continue
        if cur is not None and not depth_other:
            cur.setdefault(name, []).append((params, value))
    return events


def resolve_tz(tzid: str | None, default: ZoneInfo) -> ZoneInfo:
    if not tzid:
        return default
    tzid = tzid.strip().lstrip("/")
    for candidate in (tzid, WINDOWS_TZ.get(tzid), tzid.split("/", 1)[-1] if tzid.count("/") > 1 else None):
        if not candidate:
            continue
        try:
            return ZoneInfo(candidate)
        except (ZoneInfoNotFoundError, ValueError):
            continue
    return default


def parse_dt(params: dict, value: str, default_tz: ZoneInfo) -> tuple[datetime, bool]:
    """Return (aware datetime, is_all_day)."""
    value = value.strip()
    if params.get("VALUE", "").upper() == "DATE" or re.fullmatch(r"\d{8}", value):
        d = datetime.strptime(value[:8], "%Y%m%d")
        return d.replace(tzinfo=default_tz), True
    if value.endswith("Z"):
        return datetime.strptime(value, "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc), False
    return datetime.strptime(value[:15], "%Y%m%dT%H%M%S").replace(tzinfo=resolve_tz(params.get("TZID"), default_tz)), False


def parse_duration(v: str) -> timedelta:
    m = re.fullmatch(r"([+-])?P(?:(\d+)W)?(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", v.strip())
    if not m:
        return timedelta(0)
    sign, w, d, h, mi, s = m.groups()
    td = timedelta(weeks=int(w or 0), days=int(d or 0), hours=int(h or 0), minutes=int(mi or 0), seconds=int(s or 0))
    return -td if sign == "-" else td


def first(ev: dict, name: str):
    v = ev.get(name)
    return v[0] if v else (None, None)


def person(params: dict, value: str) -> str:
    if params.get("CN"):
        return unescape(params["CN"])
    return re.sub(r"(?i)^mailto:", "", value or "")


def naive_in(dt: datetime, tz) -> datetime:
    return dt.astimezone(tz).replace(tzinfo=None)


def expand(ev: dict, win_start: datetime, win_end: datetime, default_tz: ZoneInfo) -> list[tuple[datetime, datetime, bool]]:
    p, v = first(ev, "DTSTART")
    if v is None:
        return []
    start, all_day = parse_dt(p, v, default_tz)
    pe, ve = first(ev, "DTEND")
    if ve is not None:
        end, _ = parse_dt(pe, ve, default_tz)
        length = end - start
    else:
        pd, vd = first(ev, "DURATION")
        length = parse_duration(vd) if vd else (timedelta(days=1) if all_day else timedelta(0))
    tz = start.tzinfo

    if "RRULE" not in ev and "RDATE" not in ev:
        return [(start, start + length, all_day)] if start < win_end and start + length > win_start else []

    # Expand in the event's own wall-clock time so DST shifts stay correct.
    dtstart = start.replace(tzinfo=None)
    rs = rruleset()
    for _, rule in ev.get("RRULE", []):
        rule = re.sub(r"UNTIL=(\d{8}T\d{6})Z",
                      lambda m: "UNTIL=" + naive_in(datetime.strptime(m.group(1), "%Y%m%dT%H%M%S").replace(tzinfo=timezone.utc), tz).strftime("%Y%m%dT%H%M%S"),
                      rule)
        if all_day:
            rule = re.sub(r"UNTIL=(\d{8})(?!T)", r"UNTIL=\1T235959", rule)
        rs.rrule(rrulestr("RRULE:" + rule, dtstart=dtstart))
    for params, val in ev.get("RDATE", []):
        for item in val.split(","):
            if item.strip():
                rs.rdate(naive_in(parse_dt(params, item, tz)[0], tz))
    for params, val in ev.get("EXDATE", []):
        for item in val.split(","):
            if item.strip():
                rs.exdate(naive_in(parse_dt(params, item, tz)[0], tz))

    lo = naive_in(win_start, tz) - length - timedelta(days=1)
    hi = naive_in(win_end, tz) + timedelta(days=1)
    out = []
    for occ in rs.between(lo, hi, inc=True):
        s = occ.replace(tzinfo=tz)
        if s < win_end and s + length > win_start:
            out.append((s, s + length, all_day))
    return out


def events_from_ics(text: str, cal: dict, win_start: datetime, win_end: datetime, user_tz: ZoneInfo) -> list[dict]:
    raw = parse_components(text)
    busy_only = cal.get("show") == "busy_only"
    label = cal["label"]

    # RECURRENCE-ID overrides replace single occurrences of a series.
    overridden: set[tuple[str, str]] = set()
    for ev in raw:
        p, v = first(ev, "RECURRENCE-ID")
        if v:
            uid = first(ev, "UID")[1] or ""
            overridden.add((uid, parse_dt(p, v, user_tz)[0].astimezone(timezone.utc).isoformat()))

    out = []
    for ev in raw:
        status = (first(ev, "STATUS")[1] or "").upper()
        uid = first(ev, "UID")[1] or ""
        is_override = first(ev, "RECURRENCE-ID")[1] is not None
        for s, e, all_day in expand(ev, win_start, win_end, user_tz):
            key = (uid, s.astimezone(timezone.utc).isoformat())
            if not is_override and key in overridden:
                continue
            if status == "CANCELLED":
                continue
            item = {
                "calendar": label,
                "uid": uid,
                "start": s.astimezone(user_tz).isoformat(),
                "end": e.astimezone(user_tz).isoformat(),
                "all_day": all_day,
                "busy_only": busy_only,
                "free": (first(ev, "TRANSP")[1] or "").upper() == "TRANSPARENT",
            }
            if busy_only:
                item["title"] = f"Busy ({label})"
            else:
                item["title"] = unescape(first(ev, "SUMMARY")[1] or "(no title)")
                loc = first(ev, "LOCATION")[1]
                if loc:
                    item["location"] = unescape(loc)
                op, ov = first(ev, "ORGANIZER")
                if ov:
                    item["organizer"] = person(op, ov)
                att = [person(p, v) for p, v in ev.get("ATTENDEE", [])]
                if att:
                    item["attendees"] = att
            out.append(item)
    return out


# ---------------------------------------------------------------- config and IO
def load_env(path: Path) -> dict:
    env = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k.startswith("CAL_")})
    return env


def read_source(cal: dict, env: dict) -> str:
    if cal.get("path"):
        return Path(cal["path"]).expanduser().read_text(encoding="utf-8")
    var = cal.get("url_env")
    if not var:
        raise ValueError("no url_env or path set")
    url = env.get(var)
    if not url:
        raise ValueError(f"{var} is not set in workspace/secrets.env")
    url = re.sub(r"^webcals?://", "https://", url.strip(), flags=re.I)
    req = urllib.request.Request(url, headers={"User-Agent": "chief-of-staff-calendar/1.0", "Accept": "text/calendar"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        raise ValueError(f"HTTP {e.code} from the calendar link (it may have been reset or unpublished)") from None
    except urllib.error.URLError as e:
        raise ValueError(f"could not reach the calendar host ({e.reason.__class__.__name__}); this environment may block it") from None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", type=Path, default=ROOT / "workspace" / "config.yaml")
    ap.add_argument("--secrets", type=Path, default=ROOT / "workspace" / "secrets.env")
    ap.add_argument("--out", type=Path, default=ROOT / "workspace" / "cache" / "calendars.json")
    ap.add_argument("--date", help="first day, YYYY-MM-DD (default: today in user.timezone)")
    ap.add_argument("--days", type=int, help="number of days (default: 1 + brief.lookahead_days)")
    args = ap.parse_args()

    try:
        import yaml
    except ImportError:
        sys.exit("Missing PyYAML. Install it with: pip install pyyaml")
    if not args.config.exists():
        sys.exit(f"No config at {args.config}. Run the setup skill first.")
    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8")) or {}
    user_tz = resolve_tz((cfg.get("user") or {}).get("timezone"), ZoneInfo("UTC"))
    day0 = date.fromisoformat(args.date) if args.date else datetime.now(user_tz).date()
    days = args.days or 1 + int((cfg.get("brief") or {}).get("lookahead_days", 1))
    win_start = datetime.combine(day0, time.min, tzinfo=user_tz)
    win_end = win_start + timedelta(days=days)
    env = load_env(args.secrets)

    result = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "timezone": str(user_tz), "window": {"start": win_start.isoformat(), "end": win_end.isoformat()},
              "calendars": [], "events": []}
    for cal in cfg.get("calendars") or []:
        entry = {k: cal.get(k) for k in ("label", "role", "color", "provider", "via")}
        if cal.get("via") != "ics":
            entry.update(status="handled_by_connector", events=0)
        else:
            try:
                evs = events_from_ics(read_source(cal, env), cal, win_start, win_end, user_tz)
                entry.update(status="ok", events=len(evs))
                result["events"].extend(evs)
            except Exception as e:  # report and continue with the other calendars
                entry.update(status="failed", events=0, note=str(e))
        result["calendars"].append(entry)
        print(f"{entry['status']:<20} {entry['label']:<28} {entry['events']} events" + (f"  ({entry['note']})" if entry.get("note") else ""))

    result["events"].sort(key=lambda e: (e["start"], e["calendar"]))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {args.out} ({len(result['events'])} events)")
    return 1 if any(c["status"] == "failed" for c in result["calendars"]) else 0


if __name__ == "__main__":
    sys.exit(main())
