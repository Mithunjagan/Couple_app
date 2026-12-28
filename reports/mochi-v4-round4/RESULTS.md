# Mochi Round 4 · Quiet reactions

**Keep this experiment outside the app.** A quiet option reduced the number of arguments in which Mochi could still play. The tradeoff was less accurate mood labeling, unnecessary stillness in friendly chats and poor coverage on a small new Hindi check.

## What changed

The experiment reuses the verified Round 3 Colab classifier. No weights were trained or installed. All three configurations run the compiled Kotlin mood code on the desktop. The Round 4 prototype adds a Java decision layer that can pause expressive movement without declaring a fight. It allows eating, sleeping and yawning while paused. It can use two or three messages from both speakers to pause movement only. It checks the last two turns for objections and looks for mutual warmth before allowing a reconciliation cue. Weak evidence cannot create a spoken conflict cue.

## Results on the 1,764 earlier test cases

| Decision | Round 3 export | Round 3 with default cutoffs | Round 4 prototype |
|---|---:|---:|---:|
| Exact mood matches | 1,025 | 966 | 978 |
| Tension labels on 308 conflicts | 190 | 66 | 66 |
| Conflicts left in normal mode | 106 | 241 | 44 |
| Explicit joy or love during conflict | 1 | 0 | 0 |
| False tension labels on 1,342 non-conflicts | 59 | 3 | 3 |
| Joy or love on 648 warm chats | 249 | 272 | 295 |
| Joy or love outside those 648 chats | 4 | 10 | 10 |
| False spoken tension cues | 0 | 0 | 0 |

Round 4 put 263 of 308 arguments into still mode, one into low mood, and 44 into normal mode. Normal mode permits lively idle movements. Of the 107 previously flagged cases, 63 changed to still mode. All 44 remaining cases came from that original list. The three false tension labels reflect the stricter default cutoffs. The extra protection comes from suppressing motion under uncertainty. Only 66 conflicts received an explicit tension label.

Stillness can be inappropriate too. The prototype paused 281 non-conflict exchanges, including 100 warm chats. On 108 timelines all three configurations avoided forbidden cues at the specified checkpoints. Only 2 of 24 reconciliation timelines triggered a reconciliation cue.

## Checks on unfamiliar wording

The 48 Hindi and Hinglish cases in [round4_pairs.psv](../../tools/pet_training/v4/round4_pairs.psv) were used for iteration. The first version allowed positive movement during three variants of one serious disagreement on the older bank. The next version required a positive marker to add an expression. The last version also paused on weak low-mood signals and further objections. Results on the older cases and these 48 development examples can reflect tuning.

After freezing the decision layer, I wrote [36 more fictional examples](../../tools/pet_training/v4/round4_fresh.psv) covering 12 situations in English, Hindi and Hinglish. No exact normalized conversation matched the training data or earlier tests. These are checks written by the same author, without independent review.

| Fresh checks | Round 3 export | Round 4 |
|---|---:|---:|
| Conflicts permitting lively motion out of 15 | 7 | 5 |
| Explicit tension labels out of 15 | 6 | 0 |
| Positive reactions out of 12 warm chats | 4 | 8 |
| Exact mood matches out of 36 | 19 | 14 |

Round 4 paused 5/5 English, 4/5 Hinglish and 1/5 Hindi arguments. The five misses appear first in [review.csv](review.csv). The file also includes warm examples held still and other missed conflicts. The next priority is independently written Hindi disagreement and mutual-repair dialogue, paired with similarly worded friendly controls. Keep these five misses for regression checks.

## Verification and limits

Both baseline configurations reproduced the 1,891 prior Kotlin decisions. Each configuration ran 1,975 cases, including 60 opt-out and 19 SOS controls, and checked all 15 available animation requests per case. The prototype also passed null-input checks when consent was off or SOS was active. These are JVM decision tests. They do not verify rendered animation, speech generation, real conversations, battery or frame time.

Run [run_round4.ps1](../../tools/pet_training/v4/run_round4.ps1) with the existing debug Kotlin classes, local Android Gradle cache, Python environment and original verified Round 3 download. The script writes only to build and report directories.

[Metrics](metrics.json) · [All decisions](decisions.csv) · [Prototype code](../../tools/pet_training/v4/Round4Policy.java)
