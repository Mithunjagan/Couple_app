# Mochi V4 Round 3 · Colab verification

**The submitted run reproduced the local results. Keep the current Android model for now.** The main limitation is how confidently the app should react when the conversation is ambiguous.

## What matched

The uploaded ZIP passed integrity and internal SHA-256 checks. All 1,000 inputs, fold assignments, mood predictions and simulated movement permissions matched the local run. All 22 metric groups were recomputed from the prediction CSV. The maximum numerical difference in any model coefficient was below 0.000000000008. All four expression thresholds were identical.

The downloaded classifier scored 878/1,000 on grouped development folds, including 48/52 submitted reviews. In a separate local replay it scored 1,159/1,764 on the older bank and 38/48 on the paired Hindi and Hinglish challenge. The 48 challenge rows represent 24 situations. These fictional samples have limited independent review. The 87.8% development result cannot establish accuracy in actual use.

## What the application would choose

Desktop JVM tests used the compiled Kotlin mood and reaction logic. All 1,891 decisions matched their local counterparts for each of five configurations. The 60 opt-out and 19 SOS controls passed in every configuration. The 108 timelines had no forbidden speech events at the checkpoints, though just two of 24 reconciliation timelines produced a reconciliation cue.

| Settings | Conflicts detected / 308 | False tension / 1,342 | Normal reaction during conflict | Positive reaction during conflict | Positive mood on warm chats / 648 |
|---|---:|---:|---:|---:|---:|
| Existing V2.4 | 43 | 1 | 265 | 0 | 227 |
| Round 3 with app defaults | 66 | 3 | 241 | 0 | 296 |
| Round 3 with the exported thresholds | 190 | 59 | 106 | 1 | 268 |
| Round 3 with exploratory middle thresholds | 148 | 29 | 156 | 0 | 296 |

With the exported settings, 59 false tension labels included 17 expressions of appreciation and 13 affectionate sarcastic exchanges. None triggered a spoken conflict cue. Among true conflicts, case S1376 with hostile sarcasm triggered joy. Another 106 remained in normal mode, where lively idle motions can still occur. These are decision states. No phone, rendered animations or generated voice were tested.

**Next experiment.** Test whether a quiet idle response can suppress high-energy movement during ambiguous exchanges without calling the interaction a fight. Use independently labeled sarcasm, apologies and warm teasing. Count missed warm reactions along with false celebrations. Keep the 107 known cases in the regression set and reserve fresh conversations for evaluation.

[Verification details](verification.json) · [Raw comparison](comparison.json) · [Kotlin comparison](kotlin.json) · [107 cases to review](conflicts-to-review.csv) · [All Kotlin decisions](kotlin-decisions.csv)
