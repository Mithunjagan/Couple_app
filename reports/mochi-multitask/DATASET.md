# Mochi multilingual dialogue data

These are fictional, short conversation windows. Speaker letters indicate relative turn order. No personal identifiers, account histories or private chats are needed. The old data and submitted reviews remain intact.

| Split | Original windows | Added | Total | Scenario families |
|---|---:|---:|---:|---:|
| [Train](train.csv) | 760 | 510 | 1,270 | 154 |
| [Development](dev.csv) | 240 | 60 | 300 | 45 |
| [Reserved test](test.csv) | 0 | 90 | 90 | 6 |

Each of English, Hindi, Hinglish, Tamil and Tanglish gains 102 training, 12 development and 18 test windows. Existing mixed and emoji examples remain in the original splits. The 510 new training windows represent 22 underlying scenarios with three alternatives each in five languages. Of those windows, 180 are shorter prefixes of the longer conversations, providing supervision before the last reply. They are correlated, so do not count 510 independent scenarios.

## How labels work

The old mood label combined the interaction and individual emotion. Here, an outside complaint can have an upset speaker, a calm relationship and a still pet. Sadness can invite quiet company. A request for time after an apology keeps repair pending. A return to affection after mutual acceptance can permit a nuzzle.

| Field | Interpretation |
|---|---|
| mood | Legacy five-way interaction label for comparisons with earlier runs |
| target | Current source of distress. Partner, external or none. Blank means unknown and is masked during training. |
| feeling | Broad emotional tone at the end of the exchange |
| tension | Calm, active disagreement or unresolved hurt |
| repair | No repair in progress, pending or mutually accepted |
| movement | Suggested idle, still, company, nuzzle, hearts or hop behavior |
| speech | Silent, gentle or playful delivery |

Only the original 52 submitted reviews contain reviewed mood, target and movement fields. Forty are in training and twelve in development. Other supervision comes from synthetic scenario labels, including assignments to the original chat families. The seven tasks share a small set of authored label combinations. They are correlated, and high agreement on one task does not independently validate the others. Unknown distress targets are masked on 35 training and six development rows.

## Limits

The reserved set contains six new scenario families. Three vary the final message, three vary the preceding turn while keeping the same reply. All have three branches and five language versions. It is a diagnostic sample by the same author as the expansion. No fluent independent reviewer has adjudicated the added dialogues or their labels. The test omits some situations such as a standalone request for space. Neither the 90 cases nor the prior replay estimate real couple behavior. Keep the test rows out of future training and use new independently authored families before release.

The [audit](audit.json) includes class counts and split digests. The [builder](../../tools/pet_training/context/expanded.py) assigns labels and preserves submitted reviews. The [checks](../../tools/pet_training/context/verify_multi.py) verify speaker markers, split separation, matched triplets, token limits, weights and replay counts.
