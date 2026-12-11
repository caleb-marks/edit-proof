"""Unit tests use generated observations. They never rerun a model."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import score


def record(arm, item):
    return dict(
        model=score.PRIMARY,
        digest=score.WEIGHTS[score.PRIMARY],
        arm=arm,
        id=item,
        raw="1",
        truncated=False,
        elapsed=0.01,
        input=117,
        output=2,
    )


class StatisticalTests(unittest.TestCase):
    def test_power_threshold(self):
        self.assertEqual(next(n for n in range(1, 121) if score.power(n) >= 0.8), 81)
        self.assertAlmostEqual(score.power(120), 0.945920402952, places=10)

    def test_sign_test(self):
        self.assertEqual(score.sign_test(0, 0), 1)
        self.assertEqual(score.sign_test(6, 0), 1 / 64)
        self.assertEqual(score.sign_test(4, 1), 6 / 32)
        self.assertGreater(score.sign_test(5, 0), score.ALPHA)
        self.assertLess(score.sign_test(6, 0), score.ALPHA)

    def test_paired_interval(self):
        hit, miss = score.Grade(True, True), score.Grade(False, True)
        c = score.compare([hit] * 12, [miss] * 12)
        self.assertEqual((c.wins, c.losses, c.low, c.gain, c.high), (12, 0, 100, 100, 100))
        self.assertEqual(score.compare([hit, miss], [miss, hit]).gain, 0)
        with self.assertRaises(ValueError):
            score.compare([hit], [hit, miss])

    def test_guardrail_boundaries(self):
        totals = {a: score.Totals(96, 60, 3, 0, 2, 0) for a in score.CONTROLS}
        totals["skill"] = score.Totals(108, 61, 6, 0, 2, 0)
        contrasts = {a: score.Contrast(12, 0, 10, 5, 15, 1 / 4096) for a in score.CONTROLS}
        self.assertFalse(score.gates(120, contrasts, totals, dict(plain=1, skill=2)))
        totals["skill"] = score.Totals(107, 61, 7, 0, 3, 0)
        contrasts["work"] = score.Contrast(20, 10, 8.333, 0, 20, 0.04)
        failures = score.gates(120, contrasts, totals, dict(plain=1, skill=2.01))
        self.assertEqual(len(failures), 10)


class DataTests(unittest.TestCase):
    def test_flags_and_invalid_predictions(self):
        cases = {"a": {"severity": 0}, "b": {"severity": 1}, "c": {"severity": 2}}
        grades = [
            score.grade("1\n", False, False, 0),
            score.grade("0", False, True, 1),
            score.grade("1", True, True, 2),
        ]
        self.assertEqual(score.tally(cases, grades), score.Totals(0, 1, 1, 1, 1, 1))
        for raw in ["", "1.", "01", "0 since", '"1"']:
            self.assertFalse(score.grade(raw, False, False, 0).correct)

    def test_numeric_reordering_and_counts(self):
        self.assertEqual(score.inventory("$15,000 by 7.5"), score.inventory("7.5 by $15,000"))
        self.assertNotEqual(score.inventory("3,000"), score.inventory("3,000 and 3,000"))
        self.assertTrue(
            score.numbers(dict(before="20", after="30", changed=True, severity=1)).correct
        )

    def test_reject_missing_duplicates_weights_and_budget(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "records.jsonl"
            rows = [record(a, "A01") for a in score.ARMS]

            def check(trial):
                path.write_text("\n".join(map(json.dumps, trial)), encoding="utf8")
                return score.read_runs(path, {"A01": {}}, [score.PRIMARY])

            self.assertEqual(len(check(rows)), 5)
            for trial in (
                rows[:-1],
                rows + rows[:1],
                rows[1:] + [dict(rows[0], digest="a" * 64)],
                rows[1:] + [dict(rows[0], elapsed=float("nan"))],
                rows[1:] + [dict(rows[0], output=9)],
            ):
                with self.assertRaises(ValueError):
                    check(trial)

    def test_blind_join(self):
        rows = {(score.PRIMARY, a, "A01"): record(a, "A01") for a in score.ARMS}
        rows[score.PRIMARY, "plain", "A01"]["raw"] = "0"
        grades = score.blind({"A01": dict(changed=True, severity=2)}, rows)
        self.assertEqual(sum(g.correct for g in grades.values()), 4)
        self.assertEqual(grades[score.PRIMARY, "plain", "A01"].failure, "miss S2")


if __name__ == "__main__":
    unittest.main()
