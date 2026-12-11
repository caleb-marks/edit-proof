# Why test meaning instead of another rewriting prompt?

## Decision

Simplify the editor. Preserve the exact splice as an implementation detail. Test whether a writer can spot a changed obligation in a proposed rewrite. Keep the decision with the writer until a classifier demonstrates value. Most people already have a way to change selected text. A better claim would be fewer material mistakes with less review work.

| Candidate | Strongest evidence | What weakens it |
| --- | --- | --- |
| Review changes to obligations | Independent inspection of 300 synthetic outputs identified 11 consequential changes that the previous grader passed. Three competing checkers gave identical signals for a faithful and a reversed rescheduling example. | The 11 failures come from just 2 sources. The synthetic rate cannot estimate prevalence. A plain question may work better. |
| Transfer corrected instructions to a new chat | The largest demonstrated repeat habit in one longitudinal discovery sample. Public workarounds include files and migration tools. | Existing tools preserve recent turns. Need a downstream trial showing a better next action. |
| Edit or delete a selection | Recurrent across multiple dates in the discovery sample. | Native tools splice text already. Simple deletions usually succeeded without a skill. |
| Extract commitments | Commercial transcription tools show demand and already have speaker identities. | Missing attribution cannot be recovered from a broken transcript. |

The personal discovery sample supplied hypotheses only. No source chats, user text, personal prompts, identifying examples or logs are required to run these tests. The [competitor audit](competition.md) and [alternatives](alternatives.md) include primary complaints, workarounds and adoption evidence. A download does not establish switching or willingness to pay.

## Recheck the first 300

These records precede the 120 new pairs. The initial 200 results contain the same 20 cases on two models. Another 100 come from 20 formatted cases on the smaller model. There were 5 output methods. A follow-up AI reader inspected 131 distinct task and draft variants across those 300 outputs. It saw shuffled examples with arm names hidden, but knew the earlier experiment. Treat [ratings.csv](ratings.csv) as exploratory judgments.

The old grader accepted 213 responses. The reader rejected 16 of those, including 5 fee reversals and 6 reversed time windows. Another 4 material mistakes had already failed. Across all 60 responses per arm, the reader found 48 usable target edits each for plain and the original skill, 50 for bare assembly and 52 for Work Humanizer. The skill and bare method returned identical drafts in 44 cases. A replacement-only answer to a full-draft request accounted for 17 misses and 3,586 of 5,085 estimated outside repairs. The earlier full-draft comparisons confounded content and delivery. This experiment gives every model method the same binary output contract.

Reproduce the third-party replay with Python 3.11+ and Node 24 from the repository root. The optional command fetches 4 SHA-256-pinned source files and executes them locally on synthetic data.

~~~sh
python discovery/replay.py discovery/bench
~~~

The release decision requires review of useful outcomes and actual effort. Current results concern a component that detects differences. They say nothing about whether a change was authorized. Explicit factual updates should still change the text.
