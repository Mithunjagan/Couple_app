# Mochi V4 Round 2 · Colab verification

**Keep the current app model.** The uploaded classifiers passed file integrity and score checks. They still assign positive moods during unresolved disagreements too often to drive animations directly.

## What reproduced

ZIP integrity, all four internal SHA-256 digests and all 700 input rows matched expectations. The 161 families retained their validation folds. Recomputing the 52 sets of metrics from the submitted predictions reproduced all reported values. The checksums verify consistency within the archive.

| Model | Correct on 700 development examples | Correct on 52 reviewed examples | Predictions differing from local run |
|---|---:|---:|---:|
| Pilot | 524 | 29 | 0 |
| Character classifier | 613 | 47 | 0 |
| MiniLM classifier | 554 | 43 | 11 |
| Equal average | 629 | 45 | 2 |

The two combined changes were corrections in an English negation and a Hindi disagreement about tickets. None of the differences affected the 52 reviewed cases. The two runs used the same encoder and tokenizer file hashes but different Python, NumPy and tokenizers package versions. The precise cause of the numerical differences remains unconfirmed.

## Broader replay of the uploaded weights

The local replay loaded the exported classifiers with the pinned encoder. It scored 1,764 fictional cases with no exact normalized training matches. This earlier development bank contains related scenarios and has no separate Hindi or Hinglish group. Empty inputs default to neutral. Of these cases 308 have tense as their primary label. The false-tension column uses the bank's separate conflict flag, which marks 1,342 cases as non-conflict.

| Model | Exact mood | Tense detected out of 308 | Loving or cheerful during those 308 | False tension |
|---|---:|---:|---:|---:|
| Character classifier | 63.78% | 194 | 29 | 128 |
| MiniLM classifier | 56.75% | 164 | 62 | 141 |
| Equal average | 62.07% | 170 | 51 | 110 |

The combined model improved false tension over the character classifier by 18 cases, while missing 24 additional tense cases. Of its 51 positive guesses during tension, 29 involved hostile sarcasm and 14 involved unresolved arguments. The character classifier is the better starting point for the next experiment when the primary concern is suppressing celebratory gestures during conflict.

These are raw mood guesses. This replay did not measure the final Android rules, speech, actual 3D animations or device performance. The 700 development rows include 330 new drafts. The 52 reviewed items are 26 paired Hindi and Hinglish situations. The next test should use independently written, unseen conversations in both languages, prioritizing sarcasm, partial apologies, workplace stress and playful teasing. Keep the current 51 cases for regression testing.

[Checks and package versions](verification.json) · [Colab metrics](metrics.json) · [Prediction differences](differences.csv) · [Replay by language](regression.json) · [51 conflict errors](conflict-errors.csv) · [Replay predictions](bank-predictions.jsonl)
