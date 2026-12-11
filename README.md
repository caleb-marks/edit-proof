# Edit Proof · Who pays the $25 fee?

Members pay. Guests are exempt. An AI rewrite puts guests first and makes them pay. Every name and number survives. The policy flips.

[Watch the 30-second example](https://caleb-marks.github.io/edit-proof/) · [Make a blind call before seeing the models](https://caleb-marks.github.io/edit-proof/cases.html) · [Download MP4](demo.mp4)

## Would you ship this reviewer?

**Keep the writer in control. Drop the automatic verdict.** Across 1,200 decisions the proposed reviewer failed the [release criteria set before testing](SPEC.md). On 4B it caught every material change but flagged 58 of 60 faithful edits. On 9B it beat plain review by 1 decision and trailed the best competing instructions by 3.

| Correct out of 120 | Plain | Semdiff | Work Humanizer | Roles alone | Roles + questions | Gain vs plain, points (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3 4B | **86** | 62 | 77 | 70 | 61 | −20.83 (−29.17 to −12.50) |
| Qwen3.5 9B | 103 | 72 | **107** | 106 | 104 | +0.83 (−3.33 to +5.00) |

Removing the targeted questions recovered 9 correct decisions on 4B and 2 on 9B. An exploratory check of all 8 ways to resolve 3 disputed labels leaves the decision unchanged. Run `python sensitivity.py` to check the bounds.

[Full paired results, intervals and mistakes](RESULTS.md) · [Preregistered decision rule](SPEC.md) · [Raw decisions](results.jsonl)

## What changed the decision

1. **Recheck the grader.** Reviewing [300 earlier outputs](discovery/ratings.csv) uncovered 11 material reversals that passed automated checks. They came from 2 source tasks. Counting each as a distinct problem would inflate the evidence.
2. **Try the cheapest fix first.** [Competitor checks](discovery/competition.md) and [alternative jobs](discovery/alternatives.md) informed a [decision to test meaning review](discovery/decision.md). The proposed reviewer compares roles both ways and selects extra questions from cues in the text. Removing the questions isolates their effect.
3. **Measure the interruption.** Flagging every rewrite catches every reversal. It also asks a writer to recheck every good edit. The experiment counts both errors. In a [separate AI simulation](SIMULATION.md), 5 of 5 completed the first edit and all 5 chose manual review next time. The timed comparison found 10/10 correct in each arm. These observations measure agent behavior. Human effort, retention and referrals remain open.

## Reproduce the evidence

Clone this repository. From its root run the same offline check as [GitHub Actions](.github/workflows/verify.yml) with Python 3.13 and the standard library.

~~~sh
python verify.py
~~~

This checks the sealed cases, trial records and earlier ratings, reruns the scoring tests and compares the regenerated report with the published file. For fresh predictions start a local Ollama server and run the following commands.

~~~sh
ollama pull qwen3:4b-instruct
ollama pull qwen3.5:9b
python verify.py --rerun ../edit-proof-replication
~~~

Use an empty destination for a new run. Reusing it resumes cached predictions. See [runner and prompts](run.py) for competitor pins and [scoring code](score.py) for model digests, power and uncertainty. The reference run used Ollama 0.40.5 on a Ryzen AI 9 465 with Radeon 880M. Local activity, prompt caching and hardware affect latency. Local API charges were $0. Power consumption and hardware costs were unmetered.

## What the comparison covers

Four independent AI authors each supplied 30 sealed English pairs. Half of the 120 rewrites changed meaning by design. Randomized order, shared inputs, 8 output tokens and blinded scoring held the decision format constant across 5 methods and 2 models. Semdiff and Work Humanizer contribute adapted review instructions. The comparison covers those instructions inside the shared prompt. Full products and editing quality are outside this test.

A [second AI reader](second-reader.json) agreed on 117/120 labels. A06, A16 and D11 retain their original labels. Intervals resample cases within this constructed collection. Shared authorship, a balanced error rate and synthetic examples limit generalization to workplace drafts. The larger model also changes model generation, so size alone cannot explain a difference.
