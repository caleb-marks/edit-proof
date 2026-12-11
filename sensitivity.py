"""Exploratory accuracy bounds across all combinations of disputed labels."""

from itertools import product
import json
import score


def bounds():
    cases = score.read_cases()
    rows = score.read_runs(score.ROOT / "results.jsonl", cases, score.WEIGHTS)
    alt = json.loads((score.ROOT / "second-reader.json").read_bytes())
    disputed = [k for k in cases if cases[k]["changed"] != alt[k]]
    for m in score.WEIGHTS:
        totals = []
        for labels in product([0, 1], repeat=len(disputed)):
            revised = dict(cases)
            for k, label in zip(disputed, labels):
                revised[k] = dict(cases[k], changed=label)
            grades = score.blind(revised, rows)
            totals.append({a: sum(grades[m, a, k].correct for k in cases) for a in score.ARMS})
        print(m, len(totals), "possible keys")
        for a in score.ARMS:
            counts = [t[a] for t in totals]
            gap = [t["skill"] - t[a] for t in totals]
            print(a, min(counts), max(counts), "candidate minus arm", min(gap), max(gap))


if __name__ == "__main__":
    bounds()
