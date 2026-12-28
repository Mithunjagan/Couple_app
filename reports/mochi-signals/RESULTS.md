# Mochi external data experiment

**Keep both research packages out of the app.** The new emotion features improved the large replay but reduced some warm reactions and allowed a happy hop in one tense conversation. The separate threat detector missed 142 of 219 labeled threats. Neither classifier should trigger warnings, contact another person, diagnose abuse or replace an existing SOS control.

## What changed

The experiment trained 12 local word and character classifiers from eight external collections. The 276,828 training instances include shared texts across tasks. This count does not represent unique conversations. Seven emotion and sentiment classifiers feed a new mapping learned from the existing 1,270 fictional Mochi training windows. The five safety classifiers are kept outside the pet prediction path.

For each chat, the mapping uses mean, maximum, final and change in emotion scores over turns. The 300 fictional development rows selected 20% new predictions and 80% previous predictions. The selection score increased from 0.8640 to 0.8823 on a weighted average of seven macro F1 scores. Model selection used no test labels. Existing replays have been examined before, so these are regression measurements, not blind estimates.

| Desktop comparison | Previous | With external emotion data |
|---|---:|---:|
| Correct mood on older replay | 1,185/1,764 | 1,210/1,764 |
| Arguments identified | 231/308 | 240/308 |
| False tension on non-conflicts | 145/1,342 | 142/1,342 |
| Loving or cheerful guesses on arguments | 18/308 | 13/308 |
| Warm moods recognized | 515/648 | 520/648 |
| Positive movements on warm conversations | 318/648 | 303/648 |
| Correct mood on six reserved multilingual families | 83/90 | 84/90 |
| Correct gated movement on those families | 70/90 | 67/90 |
| Correct mood on earlier Hindi and Hinglish set | 39/48 | 40/48 |
| Correct mood on earlier 36 cases | 30/36 | 27/36 |
| Positive movements on tense cases across seven groups | 0/427 | 1/427 |

The last failure occurred on the different-ending test. Nine of ten mutual repairs still led to stillness. The 90 reserved cases improved by one Hinglish prediction. The labels are correlated translations, and the 1,764-case replay includes duplicates and empty windows. No phone rendering, thermal, battery, language generation or real partner tests were run.

## External task scores

| Task | Train | Test | Macro F1 |
|---|---:|---:|---:|
| GoEmotions, English | 43,061 | 5,377 | .419 |
| XED, English | 14,026 | 1,712 | .381 |
| BRIGHTER, English | 2,754 | 2,757 | .499 |
| BRIGHTER, Hindi | 2,550 | 1,010 | .669 |
| HinEmo, Hinglish | 32,219 | 6,899 | .712 |
| Tamil-English sentiment | 33,082 | 4,117 | .477 |
| Eight social-media classes | 49,283 | 6,178 | .961 |
| Tamil-English offensive language | 33,263 | 4,142 | .670 |
| Uli, Indian English | 5,662 | 1,103 | .564 |
| Uli, Tamil | 5,889 | 1,134 | .834 |
| Uli, Hindi | 5,388 | 1,511 | .667 |
| Civil Comments, English threats | 49,651 | 96,629 | .277 |

F1 here is averaged over the annotated labels within each task. For one-output tasks it is positive-class F1. Label sets and difficulty differ. GoEmotions test F1 varied from zero for grief, with only five positives, to about .90 for gratitude. No claim of universal emotion coverage is warranted. In particular, Tamil-English sentiment and abuse labels do not provide fine-grained Tamil emotion supervision.

The social-media score is an internal result on a deterministic text split. Keyword shortcuts, repeated patterns and near duplicates could inflate it. HinEmo agreement is measured against machine labels. Data was normalized and filtered for simple handles, links, email-like strings and long numbers. Text equality was checked within tasks and against Mochi held-out turns and windows. Cross-source near duplicates were not ruled out.

Civil Comments uses a source threat score of at least 0.5 as the positive reference. The training sample kept positives and sampled negatives. Testing retained both classes at the source distribution after text cleaning and deduplication. The threshold came from development F1. There were 77 true positives, 259 false positives and 142 misses. Precision was 22.9% and recall was 35.2%. No direct multilingual or partner-threat labels were supplied. The abuse and sentiment signals were never treated as threat labels.

## Reproducibility

See [sources and exclusions](SOURCES.md). The local workspace contains per-label JSON results, source hashes, a development selection log in `fusion.json` and decision checks in `decisions.json`. The packages contain numeric weights and code without raw posts. Each package has its own manifest. Use a separate folder when unpacking. The safety package contains no pet integration.

The source scripts live under `tools/pet_training/signals`. With the existing checkout and local assets, run `fetch.py`, `learn.py`, `original.py`, `fusion.py`, `research.py --verify` and `bundle.py` in that order. The download step gets public corpora only. The training step also expects the prior local GoEmotions splits and supplied Mendeley archive. The fitted task probes use Python 3.11, NumPy 2.4.6, SciPy 1.17.1 and scikit-learn 1.9.1. Training also used PyArrow 27.0.0.

To inspect a single task from an extracted package, run this command at its root in PowerShell, changing the task to one present in the package. It reads a fictional line from standard input. No text is saved by the probe.

```powershell
'Thanks for the lovely gift' | python tools/pet_training/signals/offline.py go --folder reports/mochi-signals
```

To use the full affect candidate locally, run `research.py` with the earlier Python environment including Torch, Transformers, Safetensors and Tokenizers. It requires the pinned files already present in `build/mochi-v4-run/weights` in the original workspace. It checks those files before inference. From a separate folder, supply the same existing weights under that relative path. The raw candidate labels and guarded decisions are experimental outputs.
