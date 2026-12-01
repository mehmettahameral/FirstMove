"""Tests for scripts/fetch_calendars.py. Run: python3 -m unittest discover tests"""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_calendars as fc  # noqa: E402

LON = ZoneInfo("Europe/London")
FIX = ROOT / "tests" / "fixtures"


def window(day="2026-12-01", days=1):
    s = datetime.fromisoformat(day).replace(tzinfo=LON)
    return s, s + timedelta(days=days)


def run(fixture, show="full", label="Cal", day="2026-12-01", days=1):
    s, e = window(day, days)
    return fc.events_from_ics((FIX / fixture).read_text(), {"label": label, "show": show}, s, e, LON)


class ICloud(unittest.TestCase):
    def setUp(self):
        self.ev = run("icloud.ics")
        self.by_title = {e["title"]: e for e in self.ev}

    def test_all_day(self):
        e = self.by_title["Mum's birthday"]
        self.assertTrue(e["all_day"])
        self.assertTrue(e["start"].startswith("2026-12-01T00:00"))

    def test_weekly_recurrence_in_december_keeps_local_time_across_dst(self):
        # Series started in October (BST); 1 Dec is GMT. Still 18:00 local.
        self.assertEqual(self.by_title["Gym, legs"]["start"], "2026-12-01T18:00:00+00:00")
        self.assertEqual(self.by_title["Gym, legs"]["location"], "PureGym")

    def test_exdate_removes_occurrence(self):
        ev = run("icloud.ics", day="2026-12-08")
        self.assertNotIn("Gym, legs", [e["title"] for e in ev])

    def test_folded_line_and_cancelled(self):
        self.assertIn("Dentist check-up with a very long title that is folded across two lines by the server", self.by_title)
        self.assertNotIn("Cancelled thing", self.by_title)

    def test_override_replaces_occurrence(self):
        titles = [e["title"] for e in self.ev]
        self.assertIn("Daily check-in (moved)", titles)
        self.assertNotIn("Daily check-in", titles)
        nxt = [e["title"] for e in run("icloud.ics", day="2026-12-02")]
        self.assertIn("Daily check-in", nxt)

    def test_count_limit(self):
        self.assertEqual([e for e in run("icloud.ics", day="2026-12-04") if e["uid"] == "standup-daily"], [])

    def test_alarm_ignored(self):
        self.assertNotIn("alarm text should be ignored", json.dumps(self.ev))

    def test_busy_only_redacts(self):
        ev = run("icloud.ics", show="busy_only", label="Family")
        blob = json.dumps(ev)
        self.assertTrue(all(e["title"] == "Busy (Family)" for e in ev))
        for secret in ("PureGym", "Dentist", "birthday"):
            self.assertNotIn(secret, blob)


class Outlook(unittest.TestCase):
    def setUp(self):
        self.by_title = {e["title"]: e for e in run("outlook.ics")}

    def test_windows_timezone_names(self):
        self.assertEqual(self.by_title["Northwind steering"]["start"], "2026-12-01T11:00:00+00:00")
        self.assertEqual(self.by_title["NY sync"]["start"], "2026-12-01T15:00:00+00:00")

    def test_people(self):
        e = self.by_title["Northwind steering"]
        self.assertEqual(e["organizer"], "Ines Duarte")
        self.assertEqual(e["attendees"], ["Mark Ellis", "sam@example.com"])

    def test_free_and_window(self):
        self.assertTrue(self.by_title["Optional webinar"]["free"])
        self.assertNotIn("Out of window", self.by_title)


class EndToEnd(unittest.TestCase):
    def test_cli_with_config(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "workspace").mkdir()
            (d / "workspace" / "config.yaml").write_text(f"""
user: {{ timezone: Europe/London }}
brief: {{ lookahead_days: 0 }}
calendars:
  - {{ label: Work, provider: outlook, via: connector }}
  - {{ label: Client, provider: outlook, via: ics, path: "{FIX / 'outlook.ics'}" }}
  - {{ label: Family, provider: icloud, via: ics, path: "{FIX / 'icloud.ics'}", show: busy_only }}
  - {{ label: Missing, provider: google, via: ics, link: missing }}
""")
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "fetch_calendars.py"), "--date", "2026-12-01"],
                               cwd=d, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stderr)  # one calendar failed
            out = json.loads((d / "workspace" / "cache" / "calendars.json").read_text())
            status = {c["label"]: c["status"] for c in out["calendars"]}
            self.assertEqual(status, {"Work": "handled_by_connector", "Client": "ok", "Family": "ok", "Missing": "failed"})
            self.assertIn("'missing' is not in workspace/calendar-links.yaml", r.stdout)
            starts = [e["start"] for e in out["events"]]
            self.assertEqual(starts, sorted(starts))


if __name__ == "__main__":
    unittest.main()
