from pathlib import Path
from collections import Counter
from statistics import median
import json
import random
import unittest
import score
import run


class Integrity(unittest.TestCase):
    def test_test_set_and_secondary_read(self):
        cases = score.read_cases()
        gold = json.loads(Path("second-reader.json").read_bytes())
        self.assertEqual(set(cases), set(gold))
        self.assertEqual(
            [k for k, x in cases.items() if gold[k] != x["changed"]], ["A06", "A16", "D11"]
        )
        self.assertEqual(len(set(x[1] for x in run.read_pairs())), 120)

    def test_schedule(self):
        rng = random.Random(20261211)
        keys = []
        for m in run.MODELS:
            cases = run.read_pairs()
            rng.shuffle(cases)
            keys.extend((m, a, k) for k, _, _ in cases for a in rng.sample(run.ARMS, len(run.ARMS)))
        actual = [json.loads(line) for line in Path("results.jsonl").read_bytes().splitlines()]
        self.assertEqual(keys, [(x["model"], x["arm"], x["id"]) for x in actual])

    def test_simulation(self):
        s = json.loads(Path("simulation.json").read_bytes())
        self.assertEqual(len(s["install"]), 5)
        self.assertEqual(median(i["elapsed"] for i in s["install"]), 20.29)
        self.assertTrue(
            all(i["installed"] and i["matched"] and not i["reused"] for i in s["install"])
        )
        cases = score.read_cases()
        trials = s["trials"]
        self.assertEqual(len(trials), 30)
        self.assertEqual(len({t["id"] for t in trials}), 10)
        self.assertEqual(len({(t["id"], t["arm"]) for t in trials}), 30)
        self.assertEqual(len({(t["id"], t["agent"]) for t in trials}), 30)
        self.assertTrue(all(cases[t["id"]]["changed"] == t["answer"] for t in trials))
        self.assertEqual(set(Counter((t["agent"], t["arm"]) for t in trials).values()), {2})
        for arm, expected in [("skill", 1.912), ("plain", 1.968), ("work", 1.916)]:
            self.assertAlmostEqual(
                median(t["elapsed"] for t in trials if t["arm"] == arm), expected
            )

    def test_discovery(self):
        import csv

        folder = Path("discovery")
        with (folder / "ratings.csv").open(encoding="utf8") as source:
            ratings = list(csv.DictReader(source))
        reviewed = {(r["block"], r["task"], r["arm"]): r for r in ratings}
        self.assertEqual(len(reviewed), 300)
        observed = set()
        for file in ["results.jsonl", "formatted-results.jsonl"]:
            for record in map(json.loads, (folder / "bench" / file).read_bytes().splitlines()):
                block = record["id"][0] + ("4" if record["model"] == score.PRIMARY else "9")
                key = block, record["id"], record["arm"]
                self.assertEqual(record["elapsed"], float(reviewed[key]["secs"]))
                observed.add(key)
        self.assertEqual(observed, set(reviewed))
        self.assertEqual(sum(int(r["auto"]) for r in ratings), 213)
        self.assertEqual(sum(int(r["material"]) for r in ratings), 15)
        reversals = Counter(r["task"] for r in ratings if r["material"] == r["auto"] == "1")
        self.assertEqual(reversals, {"W18": 5, "W19": 6})
