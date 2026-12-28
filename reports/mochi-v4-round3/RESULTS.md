# Mochi V4 · Round 3

**Keep the current APK.** The new classifier recognized 47 additional conflicts in the older regression set, but also made 22 additional false tension guesses. The app's decision rules significantly change those numbers. None of the settings tested here reliably prevents lively behavior during every argument.

## What changed

Round 3 adds 300 fictional four-turn windows to the [previous 700](../mochi-v4-round2/dataset.csv). There are 60 new situations, each in English, Hindi, Hinglish, Tamil and Tanglish, organized into 12 related groups. Topics include sarcastic praise, unresolved apologies, mutual repair, affectionate teasing, shared stress and disagreement. Only 52 rows in the full 1,000 have submitted review labels. The new drafts have no independent language review.

Both models use character TF-IDF and balanced logistic regression. Round 2's lighter classifier is the comparator because in the prior Colab replay it assigned a positive mood to 29 conflicts compared with 51 for the combined model. The existing 161 family assignments are preserved. All translations and related variations in each new group share a fold. The trained export uses all 1,000 examples. The notebook contains no private messages or test bank.

## Raw classifier results

| Evaluation | Round 2 character | Round 3 character |
|---|---:|---:|
| Correct on 1,000 development rows, grouped folds | 856 | 878 |
| Correct on the original 700, grouped folds | 613 | 629 |
| Correct on 52 reviewed examples, grouped folds | 47 | 48 |
| Correct on 48 separate Hindi and Hinglish cases | 36 | 38 |
| Hindi correct out of 24 separate cases | 19 | 21 |
| Hinglish correct out of 24 separate cases | 17 | 17 |
| Conflicts recognized out of 18 separate cases | 14 | 14 |
| False tension among 30 separate non-conflicts | 4 | 3 |
| Correct on the older 1,764-case regression bank | 1,125 (63.8%) | 1,159 (65.7%) |
| Conflicts recognized out of 308 | 194 | 241 |
| False tension among 1,342 non-conflicts | 128 | 150 |
| Loving or cheerful guesses during 308 conflicts | 29 | 22 |
| Positive guesses among 648 warm chats | 470 | 476 |

The new challenge was written before model fitting and kept outside training and the notebook. It has 24 paired language versions of 24 situations, including 9 conflicts per language. Its author also designed the training set. It is a small diagnostic with no independent adjudication. The previous bank was already used to diagnose errors and lacks dedicated Hindi or Hinglish groups. Neither evaluation is a blind release benchmark. No exact normalized chat appeared in both training and evaluation. The largest train-to-test character 3–5 gram TF-IDF cosine similarity was 0.313 for the challenge and 0.573 for the older bank after speaker markers were removed.

## Simulated movement

The standalone optional filter permits a positive movement when the top mood is loving or cheerful, its probability reaches 0.50, its lead over the second choice reaches 0.18 and the tension probability is at most 0.18. It leaves the mood label unchanged. It permitted positive motion in 3/308 conflicts and 280/648 genuinely positive cases for Round 3. For Round 2 the corresponding counts were 1 and 275. This loses too many appropriate happy reactions and still allows three inappropriate ones.

Of the 51 conflicts the earlier combined model marked positive, Round 3 identified 29 as tense, labeled 15 positive and cleared three for positive motion under this filter. The three cases were S0319, S1365 and S1366. The latter two are variants of the same sarcastic exchange.

## Android decision logic on the desktop JVM

The compiled Kotlin harness loaded the exported candidate via an evaluation-only path. The app files stayed unchanged. Raw Kotlin predictions matched Python on all 1,812 scored inputs for each tested character model. The table gives the result after the app's keyword rules, context handling and confidence checks. This path does not use the separate simulated movement filter above.

| Configuration | Exact mood out of 1,764 | Tension detected out of 308 | False tension | Normal reaction during conflict | Positive mood during conflict | Positive on 648 warm chats | Correct on 48 new cases |
|---|---:|---:|---:|---:|---:|---:|---:|
| Existing V2.4 configuration | 884 | 43 | 1 | 265 | 0 | 227 | 8 |
| Round 2, defaults | 959 | 50 | 2 | 257 | 0 | 296 | 15 |
| Round 3, defaults | 966 | 66 | 3 | 241 | 0 | 296 | 20 |
| Round 3, development thresholds | 1,025 | 190 | 59 | 106 | 1 | 268 | 27 |
| Round 3, middle thresholds | 1,016 | 148 | 29 | 156 | 0 | 296 | 28 |

The defaults use 0.70 for tension and 0.60 otherwise. The notebook's experimental export contains development thresholds of 0.35 for tense, 0.30 for low, 0.36 for cheerful and 0.85 for loving. These were selected on grouped development predictions. The middle thresholds of 0.50 for tense and low and 0.60 for positives were tested after seeing the first replay and are exploratory only. A normal reaction still permits ordinary playful behavior. Zero explicit positive predictions cannot guarantee calm movement.

All five configurations selected five spoken tension cues, none on a non-conflict. The 60 opt-out controls and 19 SOS controls passed in each run. Across 108 timelines, no forbidden speech cues were selected at the tested checkpoints. Only 2 of 24 reconciliation timelines produced a reconciliation cue. This checks decision logic without rendering the pet, generating voice lines or measuring phone performance.

## Next experiment

Keep the mood classifier and the decision to allow energetic movement separate. Test a quiet response to ambiguous tension while reserving explicit speech for stronger evidence. Collect fresh four-turn Hinglish and Hindi examples of warm sarcasm, boundaries, disagreement and mutual repair from independent reviewers. Freeze the next test set before tuning. Evaluate false tension and missed positive moments together, including the normal idle animations that can still fire during conflict.

The [portable Colab notebook](../../share/Mochi-V4/Mochi_V4_Round3_Colab.ipynb) ran in a fresh local Python kernel on CPU. It requires no GPU or cloud API. Colab execution itself was not tested. The [research ZIP](Mochi-V4-Round3.zip) contains the weights, CSV predictions, metrics and checksums. Keep it out of Android assets.

[Executed notebook](executed.ipynb) · [Training data](dataset.csv) · [Raw results](comparison.json) · [New challenge](challenge.csv) · [Original 51 cases](old_51.csv) · [Kotlin results](kotlin.json) · [Kotlin decisions](kotlin-decisions.csv)
