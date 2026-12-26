import os
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from tzclock.cli import clock_lines


class ClockTests(unittest.TestCase):
    def test_warsaw_dst_transition(self):
        before = datetime(2026, 3, 29, 0, 59, tzinfo=timezone.utc)
        after = datetime(2026, 3, 29, 1, 0, tzinfo=timezone.utc)
        first = "\n".join(clock_lines(ZoneInfo("Europe/Warsaw"), before))
        second = "\n".join(clock_lines(ZoneInfo("Europe/Warsaw"), after))
        self.assertIn("01:59:00  CET  UTC+01:00", first)
        self.assertIn("03:00:00  CEST  UTC+02:00", second)

    def test_seoul_date_rollover(self):
        lines = clock_lines(ZoneInfo("Asia/Seoul"),
                            datetime(2026, 1, 15, 20, tzinfo=timezone.utc))
        self.assertIn("2026-01-16", lines[2])
        self.assertIn("05:00:00", lines[3])

    def test_fractional_offset(self):
        lines = clock_lines(ZoneInfo("Asia/Kathmandu"),
                            datetime(2026, 1, 15, 20, tzinfo=timezone.utc))
        self.assertIn("UTC+05:45", lines[3])

    def test_naive_datetime_rejected(self):
        with self.assertRaises(ValueError):
            clock_lines(ZoneInfo("UTC"), datetime(2026, 1, 1))

    def test_module_entrypoint_with_packaged_tzdata(self):
        result = subprocess.run([sys.executable, "-m", "tzclock", "--zone", "Asia/Seoul", "--once"],
                                env={**os.environ, "PYTHONTZPATH": ""},
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Asia/Seoul", result.stdout)

    def test_invalid_zone(self):
        result = subprocess.run([sys.executable, "-m", "tzclock", "--zone", "No/Such_Zone"],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Timezone unavailable", result.stderr)


if __name__ == "__main__":
    unittest.main()
