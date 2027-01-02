import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import solbeat as sb  # noqa: E402
import solbeat_topics as topics  # noqa: E402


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



class Topics(unittest.TestCase):
    def test_daily_averages_skip_gaps(self):
        h = [{"ts": "2026-01-01T00:00:00Z", "tps": 1}, {"ts": "2026-01-01T12:00:00Z", "tps": 3},
             {"ts": "2026-01-02T00:00:00Z", "tps": None}, {"ts": "2026-01-03T00:00:00Z", "tps": 5}]
        self.assertEqual(topics.daily_averages(h, "tps"), [("2026-01-01", 2), ("2026-01-03", 5)])

    def test_every_page_renders_without_any_source(self):
        snap = {"generated_at": "2026-01-01T00:00:00Z"}
        pages = topics.build_topics(snap, [])
        self.assertEqual(set(pages), {slug for slug, _ in topics.TOPICS})
        for slug, page in pages.items():
            html = topics.render_page(slug, page, snap)
            self.assertIn("n/a", html)
            self.assertNotIn("None", html)

    def test_upcoming_epoch_follows_slot_time(self):
        snap = {"generated_at": "2026-01-01T00:00:00Z", "network": {
            "epoch": 7, "epoch_slot_index": 414000, "epoch_slots_total": 432000,
            "slot": 1000000, "slot_time_ms": 200}}
        page = topics.build_topics(snap, [])["solana-epoch"]  # 18,000 slots = 1 hour
        self.assertIn("<td>8</td><td>Jan 01, 2026 01:00 UTC</td>", page["history"])


if __name__ == "__main__":
    unittest.main()
