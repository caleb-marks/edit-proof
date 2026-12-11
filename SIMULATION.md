# Simulated product use

Five separate AI agents played office workers. Each received a fresh local folder, an isolated profile, a Windows installer, a different synthetic draft, a selected passage and the requested replacement. They could read the instructions. They drove the installed review page through visible browser controls using Playwright. A 120-second limit applied. They were told which product to use and how to isolate the test. These setups bypassed download discovery and actual human motor effort.

All 5 invoked the installer once, finished the edit and preserved the remaining characters. Median reported time from first task to completion was 20.29 seconds. Four reported having to find the review page. One retried after an encoding issue. The installer was changed to point to and open the reviewer. The original timings describe the version before that change.

## Would they choose it again?

Each agent received a second short pair and could use the reviewer or read the pair manually. All 5 chose manual review and correctly rejected a meaning change. No agent spontaneously recommended the product. This was an immediate choice in an artificial setting. Day 7 and day 30 retention, human active time, human referrals, switch rate and demand remain unobserved.

## Matched timing exercise

The same agents completed 6 additional decisions each. A seeded random draw selected 10 pairs from the synthetic benchmark. Each pair went to a different agent in each of 3 conditions. Each agent saw 2 examples per condition in shuffled order. The conditions were plain text, Work Humanizer fact guidance and candidate role guidance. Work Humanizer scored highest among the 2 specialist controls on the smaller model. This exercise was exploratory and followed that comparison.

All 3 methods returned 10 correct answers out of 10. Median measured response intervals were 1.968 seconds plain, 1.916 seconds with Work Humanizer and 1.912 seconds with the candidate. The 0.056-second gap versus plain includes tool transport, scheduling and inference. It is too small to interpret as useful time saved. Agents could infer the treatment from the guidance. These are AI timings for the prompt comparison. No one measured a person's reading time.

See [anonymized records](simulation.json). Published records contain numeric decisions and metrics only. The study supplies a reason to simplify the experience and no evidence for a claim of human time savings.
