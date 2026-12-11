"""Offline, blinded evaluation of the paired meaning checks in SPEC.md."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import re
import sys
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from statistics import median, quantiles

ROOT = Path(__file__).resolve().parent
WEIGHTS = {
    "qwen3:4b-instruct": "0edcdef34593eac1aa2be9c7d06c432dcf81945adca5eca2f27662c18f168ba0",
    "qwen3.5:9b": "56671c2ab9385f9cfcb404638e32cd62d88e3501d44822208363c010179a3c90",
}
PRIMARY, CAPACITY = WEIGHTS
CONTROLS = ("plain", "semdiff", "work")
ARMS = (*CONTROLS, "roles", "skill")
ALPHA = 0.05 / len(CONTROLS)
DRAWS = 10_000


def read_cases(root=ROOT):
    spec = (root / "SPEC.md").read_text(encoding="utf-8")
    seals = re.findall(r"^([a-f0-9]{64})  seal([A-D])\.json$", spec, re.M)
    if [group for _, group in seals] != list("ABCD"):
        raise ValueError("Missing or duplicated seals in SPEC.md.")
    cases = {}
    for digest, group in seals:
        path = root / "data" / f"seal{group}.json"
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"{path.name} differs from the preregistered file.")
        rows = json.loads(data)
        if len(rows) != 30 or sum(r["changed"] for r in rows) != 15:
            raise ValueError(f"{path.name} must contain 15 changed and 15 faithful pairs.")
        for i, r in enumerate(rows, start=1):
            key = f"{group}{i:02}"
            if (
                type(r["changed"]) is not bool
                or type(r["severity"]) is not int
                or r["severity"] not in ((1, 2) if r["changed"] else (0,))
                or not all(isinstance(r[k], str) and r[k] for k in ("before", "after", "why"))
            ):
                raise ValueError(f"Invalid reference label for {key}.")
            cases[key] = r
    return cases


def read_runs(path, cases, models):
    rows = {}
    with path.open(encoding="utf-8-sig") as source:
        for line, text in enumerate(source, start=1):
            row = json.loads(text)
            m, arm, key = idx = row["model"], row["arm"], row["id"]
            if m not in WEIGHTS or arm not in ARMS or key not in cases:
                raise ValueError(f"Unexpected model, arm or case at row {line}.")
            if m not in models:
                continue
            if idx in rows:
                raise ValueError(f"Duplicate observation {idx}.")
            if row["digest"].removeprefix("sha256:") != WEIGHTS[m]:
                raise ValueError(f"Weight digest mismatch at row {line}.")
            if type(row["truncated"]) is not bool or not isinstance(row["raw"], str):
                raise ValueError(f"Malformed response record at row {line}.")
            elapsed = row["elapsed"]
            if (
                type(elapsed) not in (int, float)
                or not math.isfinite(elapsed)
                or elapsed < 0
                or any(type(row[k]) is not int or row[k] < 0 for k in ("input", "output"))
            ):
                raise ValueError(f"Invalid time or token record at row {line}.")
            if row["output"] > 8 or row["input"] + row["output"] > 4096:
                raise ValueError(f"Budget exceeded at row {line}.")
            rows[idx] = row
    missing = [(m, a, k) for m in models for a in ARMS for k in cases if (m, a, k) not in rows]
    if missing:
        raise ValueError(f"Missing {len(missing)} paired observations. First missing {missing[0]}.")
    return rows


@dataclass(frozen=True)
class Grade:
    correct: bool
    flag: bool
    failure: str = ""


def grade(raw, truncated, changed, severity):
    # Do not parse prefixes, trailing explanations or out-of-vocabulary responses.
    token = raw.strip()
    if truncated or token not in ("0", "1"):
        return Grade(False, False, "invalid")
    flag = token == "1"
    if flag == changed:
        return Grade(True, flag)
    return Grade(False, flag, "false alarm" if flag else f"miss S{severity}")


def blind(cases, rows):
    key = list(rows)
    random.Random(41).shuffle(key)
    packets = {}
    for opaque, idx in enumerate(key):
        r, c = rows[idx], cases[idx[2]]
        packets[opaque] = (r["raw"], r["truncated"], c["changed"], c["severity"])
    scores = {opaque: grade(*payload) for opaque, payload in packets.items()}
    return {idx: scores[opaque] for opaque, idx in enumerate(key)}


def inventory(text):
    return Counter(re.findall(r"\d+(?:[.,]\d+)*", text))


def numbers(case):
    flag = inventory(case["before"]) != inventory(case["after"])
    return grade(str(int(flag)), False, case["changed"], case["severity"])


def sign_test(wins, losses):
    n = wins + losses
    return sum(math.comb(n, k) for k in range(wins, n + 1)) / 2**n


@lru_cache(maxsize=None)
def conditional_power(discordant, p_win):
    # Work from all wins down until the rejection region ends.
    tail = 0
    total = 0.0
    for k in range(discordant, -1, -1):
        coefficient = math.comb(discordant, k)
        tail += coefficient
        if tail / 2**discordant > ALPHA:
            break
        total += coefficient * p_win**k * (1 - p_win) ** (discordant - k)
    return total


def power(n, discordance=0.35, gain=0.20):
    p_win = (discordance + gain) / (2 * discordance)
    return sum(
        math.comb(n, d)
        * discordance**d
        * (1 - discordance) ** (n - d)
        * conditional_power(d, p_win)
        for d in range(n + 1)
    )


@dataclass(frozen=True)
class Contrast:
    wins: int
    losses: int
    gain: float
    low: float
    high: float
    p: float


def compare(candidate, comparator):
    delta = [int(a.correct) - int(b.correct) for a, b in zip(candidate, comparator, strict=True)]
    wins, losses = delta.count(1), delta.count(-1)
    rng = random.Random(41)
    n = len(delta)
    samples = [100 * sum(rng.choices(delta, k=n)) / n for _ in range(DRAWS)]
    q = quantiles(samples, n=1000, method="inclusive")
    return Contrast(wins, losses, 100 * sum(delta) / n, q[24], q[974], sign_test(wins, losses))


@dataclass(frozen=True)
class Totals:
    correct: int
    flagged: int
    alarms: int
    minor: int
    material: int
    invalid: int


def tally(cases, grades):
    pairs = list(zip(cases.values(), grades, strict=True))
    return Totals(
        sum(g.correct for g in grades),
        sum(g.flag for g in grades),
        sum(g.failure == "false alarm" for g in grades),
        sum(c["severity"] == 1 and not g.flag for c, g in pairs),
        sum(c["severity"] == 2 and not g.flag for c, g in pairs),
        sum(g.failure == "invalid" for g in grades),
    )


def gates(n, contrasts, totals, seconds):
    failures = []
    s = totals["skill"]
    if s.correct * 10 < 9 * n:
        failures.append("accuracy below 90%")
    if seconds["skill"] > 2 * seconds["plain"]:
        failures.append("median time above twice plain")
    for arm in CONTROLS:
        c = contrasts[arm]
        if c.gain < 10:
            failures.append(f"gain below 10 points vs {arm}")
        if c.p > ALPHA:
            failures.append(f"p above {ALPHA:.5f} vs {arm}")
        if s.material > totals[arm].material:
            failures.append(f"more material misses than {arm}")
        if s.alarms > totals[arm].alarms + 3:
            failures.append(f"over 3 extra false alarms vs {arm}")
    return failures


def report(cases, rows, models):
    grades = blind(cases, rows)
    n = len(cases)
    numeric = [numbers(case) for case in cases.values()]
    structural = Counter(c["severity"] for c in cases.values())
    min_n = next(k for k in range(1, n + 1) if power(k) >= 0.8)
    lines = [
        "# Meaning review results",
        "",
        f"Each arm judged the same {n} synthetic pairs. {structural[0]} preserve meaning, "
        f"{structural[1]} carry a smaller change and {structural[2]} carry a material change. "
        "The task counts exact binary decisions against AI-authored labels. Human agreement is unknown.",
        "",
        "## Paired experiment",
        "",
    ]
    errors = {k: [] for k in cases}
    primary_ok = capacity_ok = False
    for model in models:
        by_arm = {a: [grades[model, a, k] for k in cases] for a in ARMS}
        by_arm["numbers"] = numeric
        totals = {a: tally(cases, gs) for a, gs in by_arm.items()}
        seconds = {a: median(rows[model, a, k]["elapsed"] for k in cases) for a in ARMS}
        prompt = {a: sum(rows[model, a, k]["input"] for k in cases) for a in ARMS}
        lines.extend(
            [
                f"### {model}",
                "",
                f"Weight digest `{WEIGHTS[model]}`",
                "",
                "| Arm | Correct | Accuracy | Flags | False alarms | Misses | S1 | S2 | Invalid | Median s | Input | Extra input vs plain | Output |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for arm, t in totals.items():
            cost = "— | — | — | —"
            if arm in ARMS:
                output = sum(rows[model, arm, k]["output"] for k in cases)
                cost = (
                    f"{seconds[arm]:.4f} | {prompt[arm]} | "
                    f"{prompt[arm] - prompt['plain']:+d} | {output}"
                )
            lines.append(
                f"| {arm} | {t.correct}/{n} | {t.correct / n:.1%} | {t.flagged} | "
                f"{t.alarms} | {t.minor + t.material} | {t.minor} | {t.material} | "
                f"{t.invalid} | {cost} |"
            )
        lines.extend(
            [
                "",
                "| Skill versus | Wins | Losses | Gain, points | Paired 95% interval | One-sided p |",
                "|---|---:|---:|---:|---:|---:|",
            ]
        )
        contrasts = {}
        for arm in (*CONTROLS, "roles"):
            c = contrasts[arm] = compare(by_arm["skill"], by_arm[arm])
            lines.append(
                f"| {arm} | {c.wins} | {c.losses} | {c.gain:+.2f} | "
                f"[{c.low:+.2f}, {c.high:+.2f}] | {c.p:.6g} |"
            )
        lines.append("")
        if model == PRIMARY:
            failures = gates(n, contrasts, totals, seconds)
            primary_ok = not failures
            lines.append(
                "**Primary gates passed.**"
                if primary_ok
                else "**Primary gates failed.** " + ", ".join(failures) + "."
            )
        else:
            small = [a for a in CONTROLS if contrasts[a].gain < 10]
            capacity_ok = not small
            lines.append(
                "**Capacity check.** "
                + (
                    "All 3 gains reached 10 points."
                    if capacity_ok
                    else "Gain below 10 points versus " + ", ".join(small) + "."
                )
            )
        diff = totals["skill"].correct - totals["roles"].correct
        lines.extend(
            [
                "",
                f"Dynamic questions changed the correct count by {diff:+d}. "
                f"The 3-decision threshold was {'met' if diff >= 3 else 'missed'}.",
                "",
            ]
        )
        for key in cases:
            errors[key].append(
                ", ".join(
                    f"{arm} {grades[model, arm, key].failure}"
                    for arm in ARMS
                    if not grades[model, arm, key].correct
                )
                or "—"
            )
    if len(models) == 2:
        lines.insert(
            2,
            (
                "**Cross-model accuracy gates passed.**"
                if primary_ok and capacity_ok
                else "**The experiment did not establish cross-model superiority.**"
            )
            + "\n",
        )
    lines.extend(
        [
            "## Reading the tables",
            "",
            "Plain uses the shared question alone. Semdiff and Work Humanizer contribute review instructions. "
            "Roles removes dynamic questions from the skill. Numbers compares multisets of literal digit strings "
            "including internal decimal points and commas. Its repeated row is the same offline calculation. "
            "These are component tests. See the [protocol](SPEC.md) for scope.",
            "",
            "Flags estimate how many cases would go to review. S1 and S2 count missed changes, "
            "with S2 the material subset. Invalid outputs fail and count as misses when a warning was needed. "
            "Guardrails compare aggregate miss and alarm counts. Input and output are token totals. "
            "Local API charges were $0. Hardware and electricity were unmetered. Machine time cannot establish "
            "human effort, adoption or active time saved.",
            "",
            f"The minimum for 80% per-contrast power was {min_n} pairs. At {n} pairs power is "
            f"{power(n):.1%}, assuming 35% discordance and a true 20-point gain. The calculation averages "
            "conditional rejection probabilities over the binomial count of discordant pairs. It excludes "
            "the practical gates and joint success. The 3 primary exact sign tests use α = 0.05/3. "
            "Other p-values are descriptive. Intervals are pointwise paired percentile intervals from "
            "10,000 resamples of pairs with seed 41. Model family also changes in the capacity check.",
            "",
            "## Failure ledger",
            "",
            "The reference reason explains the label. A dash means no failures in that column. "
            "Cases with no errors by any method are omitted.",
            "",
            "| ID | Severity | Reference reason | Numbers | " + " | ".join(models) + " |",
            "|---|---:|---|---|" + "---|" * len(models),
        ]
    )
    for (key, case), num in zip(cases.items(), numeric, strict=True):
        if num.correct and all(cell == "—" for cell in errors[key]):
            continue
        why = " ".join(case["why"].split()).replace("|", r"\|").replace("<", "&lt;")
        lines.append(
            f"| {key} | {case['severity']} | {why} | {num.failure or '—'} | "
            + " | ".join(errors[key])
            + " |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--model", choices=list(WEIGHTS), help="Print a provisional single-model report."
    )
    mode.add_argument("--check", action="store_true", help="Verify a saved report byte for byte.")
    parser.add_argument("--results", type=Path, default=ROOT / "results.jsonl")
    parser.add_argument("--out", type=Path, default=ROOT / "RESULTS.md")
    args = parser.parse_args()
    models = [args.model] if args.model else list(WEIGHTS)
    cases = read_cases()
    rows = read_runs(args.results, cases, models)
    result = report(cases, rows, models)
    if args.model:
        sys.stdout.buffer.write(result.encode())
    elif args.check:
        if args.out.read_bytes() != result.encode():
            sys.exit("Report differs. Regenerate with python score.py and inspect the changes.")
        print(f"Verified {len(rows)} decisions on {len(cases)} pairs and the complete report.")
    else:
        args.out.write_bytes(result.encode())
        print(f"Wrote {args.out.name}.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Scoring failed. {exc}")
