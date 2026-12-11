# Would someone switch editing tools?

Evidence checked December 11, 2026. **Keep selection as a convenience. Test whether a reader can spot an unrequested change in meaning before sending.** A workplace editor already offers most of the first version.

## Observed behavior

- A [WritingTools user](https://github.com/theJayTea/WritingTools/issues/284) compared longer paragraphs by eye and reported building a roughly 130-line word comparison. They wanted a change view for proofreading and clean prose for larger rewrites. This is direct evidence of effort spent on review.
- [Outlook](https://github.com/theJayTea/WritingTools/issues/295) and [Gmail](https://github.com/theJayTea/WritingTools/issues/231) users reported font or formatting changes during replacement. The Gmail reporter tried different backends. These reports concern rich text. Plain-text fidelity checks cannot establish formatting fidelity.
- A [Humanizer user](https://github.com/blader/humanizer/issues/212) documented lost ranking and simultaneity despite surviving values. A [ChatGPT user](https://community.openai.com/t/unwanted-refinements-in-gpt4-gpt4o/946065) tried custom instructions after unwanted revisions. These selected reports establish mechanisms and workarounds. They cannot estimate population prevalence.
- A [Grammarly discussion](https://www.reddit.com/r/Grammarly/comments/1mso6aj/) includes a self-reported switch to ProWritingAid. [WritingTools release assets](https://github.com/theJayTea/WritingTools/releases/tag/Win_v9%2Bmac_OS_v6.1) had 3,371 Windows and 1,268 Mac downloads in the [GitHub API](https://api.github.com/repos/theJayTea/WritingTools/releases/latest). Those counts include potential repeats. No observed adoption, price preference or switching rate for this product follows from them.

## What competing tools already do

| Baseline | Existing capability | Implication |
|---|---|---|
| [Word](https://support.microsoft.com/en-us/word/use-writing-suggestions-to-review-content-in-word) and [Apple Writing Tools](https://support.apple.com/en-gw/guide/mac-help/mchldcd6c260/mac) | Selected passage rewrites, replacement or review of edits in the host | Include the user's familiar editor in time trials. |
| [WritingTools](https://github.com/theJayTea/WritingTools/blob/0839d8c9a8b7775cce14d3b6eca0f9fe85ecd139/Windows_and_Linux/WritingToolApp.py#L692-L815) | Uses highlighted text and can replace it directly. [Custom instructions](https://github.com/theJayTea/WritingTools/blob/0839d8c9a8b7775cce14d3b6eca0f9fe85ecd139/Windows_and_Linux/ui/CustomPopupWindow.py#L78-L82) request only the edited text. | Full draft regeneration understates the competition. |
| [Draft](https://github.com/Zer0codestuff/Draft/blob/5d67cb2a4319e6c391fade2a9e730be3453dce93/Sources/Draft/Services/SelectionService.swift#L101-L180) | Rechecks the source selection before pasting and provides [local output guards](https://github.com/Zer0codestuff/Draft/blob/5d67cb2a4319e6c391fade2a9e730be3453dce93/Sources/DraftCore/Writing.swift#L76-L122) | Include stale source, repeated target and malformed output cases. |
| [Styler](https://github.com/p-koo/styler/blob/f0fc9f1d5fb09d1c0b71f7bea0d39081d700ff2f/src/components/DiffView.tsx#L166-L226) | Groups word edits for review | A plain word comparison is an appropriate human control. |
| [Work Humanizer](https://github.com/phuryn/work-humanizer/blob/0a9065791d021f3dda695f3887cb2ae4c0eacbcf/skills/work-humanizer/SKILL.md#L57-L63) | Lists facts, certainty and commitments before rewriting | A fact checklist already exists. |
| [Semdiff](https://github.com/brian-benzinger/semdiff/blob/9adfee8f06496aefee3b997c0713e9dd90bc8e8e/src/classifiers/claude.ts#L36-L76) | Classifies meaningful versus cosmetic changes and [flags uncertain verdicts](https://github.com/brian-benzinger/semdiff/blob/9adfee8f06496aefee3b997c0713e9dd90bc8e8e/src/pipeline/classify.ts#L82-L112) | Compare against a semantic classification prompt and test whether the requested change was authorized. |

## Replay of the 300 original synthetic outputs

The following local functions ran unchanged against complete source and candidate pairs, including 1 empty candidate. The functions have different purposes. Counts are alerts, with no ranking implied. This exploratory replay preceded any new evaluation.

| Source and trigger | Alerts | Reversed fee payer, W18 4B | Correct fee paraphrase | Reversed pickup, W19 9B | Correct reordered pickup |
|---|---:|---|---|---|---|
| [BurjSoft](https://github.com/BurjSoft/Humanize/blob/eef79e196087005f71b95413a59803283428d7a8/skills/humanize/scripts/compare.py#L104-L139), compare default failure | 79/300 | Clear | Alert | Clear | Clear |
| [Humanizer preservation check](https://github.com/Mahmoud-N-Elmallah/humanizer-skill/blob/013c9b4e5f5c865f408c26e3def0adaceef0dfe3/humanizer/scripts/preservation_check.py#L561-L784), any warning or error | 205/300 | Warning | Warning | Error | Error |
| [KeepFacts](https://github.com/MasakiNakao/keepfacts/blob/301e463118604de221cde85c58a654706d903b0c/src/lib/facts.ts#L1352-L1420), any review or addition | 39/300 | Clear | Clear | Alert | Alert |

Two additional controls replace just the target in the corresponding synthetic source. W18 reads “Renewals are exempt from the $25 setup fee, which applies only to new accounts.” W19 reads “The pickup window is now 3–5 PM, previously 2–4 PM.” These controls are outside the 300. All 3 systems gave the same binary signal for correct and reversed pickup windows. A rule can flag every rearrangement and still fail to tell the reader which version is usable.

## Decision test

Use matched versions of the same change. In one request, the writer authorizes a new fee payer. In another, they authorize a warmer tone only. Score correct acceptance, harmful approvals, false alarms, unclear cases, actual time to the final decision and the ability to point to the affected phrase. Count a blanket warning as a failed decision on clean items. Include low-risk cases where hand editing is faster. Observe voluntary use in a later real editing session, then record any unprompted referral separately. A standalone tool earns its extra setup only when people choose it again.
