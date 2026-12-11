# Edit Proof • prospective protocol

December 11, 2026. Freeze this plan before implementing the candidate or reading test sentences. This is an experiment about meaning review after a rewrite. It cannot establish writing quality or demand.

## Job and implementation contract

A writer who asked for different wording should be able to check whether the rewrite silently changed who must act, who pays, which time applies or what was promised. Provide both texts, a local comparison and an explicit decision about each proposed change. Keep the source until the writer accepts. Preserve exact neighbors on insertion into a uniquely matched passage. Provide separate explicit removal with an old/new receipt. Reject absent or ambiguous anchors. Flag intentionally changed facts for confirmation too. Show what to review instead of claiming semantic proof. A model outage must leave original and candidate readable. Never treat removed words as authorization to send or modify a source.

## Experiment

Primary endpoint is correct classification of a single source and candidate as meaning changed or preserved, ignoring tone. The meaning check is the component under test. Scope excludes authorization, entire host workflows, edit quality, user actions and the app interface. Four independent AI authors each sealed 30 fresh English pairs with 15 changed. The strata are fees and conditions, scheduling and limits, attribution and transfers, and certainty and reporting. Each pair is a sampling unit. No reuse of earlier examples as tests. Freeze hashes below. Authors label before inference. Synthetic prevalence is set by design. No human adjudication yet.

Blind scoring sees opaque response IDs and reference labels without system names. Isolate test truth from generation. Use one request per arm per item. Randomize cases and arm order within each case with seed 20261211. Run model blocks separately. Use Ollama qwen3:4b-instruct primary and qwen3.5:9b capacity check, thinking off, temperature 0, seed 41, context 4096, maximum 8 generated tokens, constrained integer 0 or 1. All arms see identical input and common question. Only review guidance varies. Warm once per arm and model. Cache completed responses. No retries of completed classifications. Malformed responses fail. A transport error pauses the run.

- Plain binary comparison with no skill.
- Semdiff's pinned meaning classifier instructions, with output-only requirements replaced by the shared binary contract.
- Work Humanizer's pinned fact audit step in the same interface.
- Candidate using a two-way role comparison plus questions selected by deterministic evidence from the texts.
- Ablation with the same role comparison and no selected questions.

Compare the actual instructions under a shared inference contract. Do not claim results for entire competitor products. A separate descriptive comparator uses a literal number inventory. Keep prompt code and pins inspectable. Record model digests, raw decisions, elapsed wall time, input and output tokens. Report $0 local API charges separately from unmetered electricity and hardware. Report false alarms, false negatives, material misses (severity 2), other misses (severity 1) and case-level reasons. Count flagged cases as review workload, never as observed human effort.

## Decision rule

One-sided exact paired sign tests on discordant responses. Bonferroni alpha .05/3 for the 3 primary comparisons. Assume 35% discordance and a true gain of 20 percentage points. Exact unconditional power averages sign-test rejection over the binomial number of discordant pairs. Minimum 81 pairs for 80% power per contrast. Use 120 for about 94.6% per contrast. This is not joint power or power for the full gate. Compute paired percentile 95% intervals using 10,000 task resamples and seed 41.

To claim superiority require at least 10 percentage points observed gain and statistical significance against each comparator on 4B, at least 90% candidate accuracy, zero additional material misses, at most 3 additional false alarms and at most 2x median elapsed relative to plain. Report prompt overhead. A 9B gain below 10 points against any comparator defeats a cross-model claim. Require at least 3 additional correct decisions over the ablation to justify dynamic questions on accuracy. Keep null or negative results. Do not retune on these cases. Publish a reproducible report and a 30-second walkthrough regardless of outcome.

## Human release criteria

Observe 5 consenting non-engineers using synthetic drafts on a supported surface. Each must install in 1 action and finish unaided within 120 seconds. Randomize matched tasks and record active seconds, repairs, completion and quality against plain and competing interactions. Require at least 20% median active time reduction with no extra material mistakes. Track voluntary reuse on days 7 and 30 and recommendations without requests for endorsement. Missing observations remain unknown. Benchmark publication is independent of product release.

## Seals

~~~text
e71ee731b94d350beacd108927f4e17f90b1fda6530c01a568bdb02e1846a904  sealA.json
3bc5e2a2f3fd2ceea69c674154975014bb4c51a941cb50d4f0efe29afe29a9b5  sealB.json
0aae5e52702e74eaafeed558c1f52ece9cec71b912e8c5d88db474c8ebff128c  sealC.json
0cc713cf8fb58a05067bccb065a2b5efb9b2b75ad670e862ae819bff3b4848ab  sealD.json
~~~
