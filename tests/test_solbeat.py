import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import solbeat as sb  # noqa: E402


class Simd525(unittest.TestCase):
    def test_nearest_step(self):
        for ms, want in [(405, (0, 400)), (352, (1, 350)), (305, (2, 300)),
                         (217, (4, 200)), (150, (4, 200))]:
            self.assertEqual(sb.simd525_step(ms), want)


class ChangeZscore(unittest.TestCase):
    def setUp(self):
        # Steady ~1%/day growth with small wobble: a trend, not an anomaly.
        self.trend = [100.0]
        for i in range(89):
            self.trend.append(self.trend[-1] * (1.01 + 0.002 * (-1) ** i))

    def test_trend_is_not_an_anomaly(self):
        self.assertEqual(sb._grade(sb._change_zscore(self.trend[-1], self.trend), "change_"), "ok")

    def test_sudden_drop_is(self):
        self.assertEqual(sb._grade(sb._change_zscore(self.trend[-1] * .9, self.trend), "change_"), "serious")

    def test_missing_data(self):
        self.assertIsNone(sb._change_zscore(None, self.trend))
        self.assertIsNone(sb._change_zscore(1, []))
        self.assertIsNone(sb._change_zscore(1, [0] * 20))


class Atom(unittest.TestCase):
    def test_newest_first_https_only(self):
        entry = ('<entry><title>{0}</title><link href="{1}"/>'
                 '<updated>{2}T00:00:00Z</updated></entry>')
        raw = ('<feed xmlns="http://www.w3.org/2005/Atom">'
               + entry.format("old", "https://x.test/1", "2026-01-01")
               + entry.format("new", "https://x.test/2", "2026-02-01")
               + entry.format("bad", "javascript:alert(1)", "2026-03-01") + "</feed>")
        self.assertEqual([i["title"] for i in sb.parse_atom(raw)], ["new", "old"])


if __name__ == "__main__":
    unittest.main()
