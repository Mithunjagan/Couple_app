# Mochi V4 Colab pilot review

**Decision — keep the existing app configuration.** The pilot ran successfully. More tension was detected, including in conversations about affection and grief. The raw model should stay outside the APK.

## What the uploaded run measured

The four grouped development folds cover 370 fictional conversations in 106 families. The baseline omits Hindi and Hinglish when fitting each fold. Both models are scored on the same held-out rows. All labels are provisional. This measures the top mood prediction before any Android rules, confidence cutoff, speech or animation.

| Language | Baseline correct | Pilot correct | Conflicts caught | False tension among non-conflicts |
|---|---:|---:|---:|---:|
| English | 89/106 | 88/106 | 25/26 | 8/80 |
| Tamil | 89/106 | 89/106 | 25/26 | 3/80 |
| Tanglish | 93/106 | 90/106 | 26/26 | 5/80 |
| Hindi | 7/26 | 13/26 | 8/10 | 8/16 |
| Hinglish | 16/26 | 18/26 | 8/10 | 4/16 |

The pilot corrected 17 guesses and introduced 13 errors, moving from 294/370 to 298/370. The Hindi and Hinglish rows are paired versions of the same 26 situations. With only 26 rows per language, one changed prediction shifts accuracy by 3.85 percentage points.

In Hindi the pilot missed all three loving examples. It classified gratitude and affection as tense and reconciliation as neutral. Both languages misread a reassurance about a shop dispute, a workplace complaint, grief and gratitude as conflict. Both missed unresolved hurt after an apology.

## Verification

- The archive passed CRC and SHA-256 checks against its internal manifest. I recomputed the metrics from the review rows. No family crossed validation folds.
- All training inputs and draft labels matched the local run. The saved Colab run used scikit-learn 1.6.1 and the original local run used 1.9.1. Despite the same seed, 79/106 families changed fold number. Reusing the Colab assignments locally reproduced all 740 predictions across the two classifiers. The two final full-data models had identical vocabulary and IDF, with maximum absolute weight difference below 0.000000000001.
- The older 1,764-case regression bank has no dedicated Hindi or Hinglish category. Comparing the raw V3 and V4 classifiers there, exact accuracy moved from 66.10% to 66.04%. Missed conflicts fell from 144 to 137 while false tension rose from 115 to 128. This is a development comparison on previously seen scenarios, with no exact normalized training windows in the bank.

## Next experiment

1. Give each fluent reviewer a fresh copy of the [52-row review sheet](review-hindi-hinglish.csv). Use one mood from neutral, loving, cheerful, low, tense or uncertain. Mark the target of distress as partner, external, unclear or none. Record an acceptable reaction, including silence. Resolve disagreements before comparing with [the model errors](pilot-errors.csv).
2. Add original Hindi and Hinglish conversations covering the same phrases with different targets. Contrast anger at a partner with anger at someone else, denial with accusation, ongoing hurt with mutual repair and affection with sarcasm. Include multiple writers, scripts and spellings. Keep related variants together.
3. Reuse the [saved family assignments](verification.json) for comparable reruns of this pilot. Freeze separate families for the next independent test before expanding the training set. Compare conflict recall at a fixed false-alert budget and check changes in the other languages. Evaluate the Android decision and animation paths separately before considering a model update.
