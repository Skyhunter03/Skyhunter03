import unittest
from stats import streaks


class Streaks(unittest.TestCase):
    def test_empty_today_keeps_streak(self):
        days = [("2026-01-01", 1), ("2026-01-02", 3), ("2026-01-03", 0)]
        self.assertEqual(streaks(days, "2026-01-03")[0], 2)

    def test_gap_breaks_current_streak(self):
        days = [("2026-01-01", 1), ("2026-01-02", 0), ("2026-01-03", 5)]
        self.assertEqual(streaks(days, "2026-01-03")[:2], (1, 1))

    def test_longest_and_active(self):
        days = [("2026-01-0%d" % i, c) for i, c in enumerate([2, 2, 2, 0, 1, 0, 0], 1)]
        cur, longest, active, last = streaks(days, "2026-01-07")
        self.assertEqual((cur, longest, active, last), (0, 3, 4, "2026-01-05"))

    def test_future_days_ignored(self):
        days = [("2026-01-01", 1), ("2026-01-02", 9)]
        self.assertEqual(streaks(days, "2026-01-01"), (1, 1, 1, "2026-01-01"))

    def test_no_activity(self):
        self.assertEqual(streaks([], "2026-01-01"), (0, 0, 0, ""))


if __name__ == "__main__":
    unittest.main()
