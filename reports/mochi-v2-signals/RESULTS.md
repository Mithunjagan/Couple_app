# Mochi V2 signal experiments

The Android change quiets movement locally. The threat classifiers and the six-emotion classifier are offline research tools. They have no connection to SOS, notifications, partner messaging, pet memory or production chat analysis. Do not rely on a negative result to establish safety or a positive result to infer intent.

## What changed on Android

With chat awareness enabled, the pet screen uses the existing local analyzer plus a 133,184-byte character model. It processes up to four recent nonblank turns in memory and needs both speakers. It skips oversized turns, leaves existing low or tense reactions in place and keeps SOS first. A pause stops playful animations and idle selection. Eating, sleeping, yawning and looking around are allowed. A pause cannot announce an argument, produce a reconciliation cue or add a new mood to the voice prompt. The pet still has its existing speech behavior for other cues. A separate last-turn rule covers direct ridicule or objections after earlier laughter. Missing guard weights leave the existing analyzer in control.

The guard learned from 1,420 fictional windows, including 150 new ones in five varieties. Its 0.60 threshold was selected on 300 development examples. Of 166 pause targets it caught 129, with ten other pauses including three of 107 warm windows. The replay was reused during debugging and is a regression check. It does not estimate accuracy on private conversations.

The JVM replay uses the actual assets and Kotlin decision code at 14:00, energy 80. It compares the existing rules plus the ridicule fix with the same code plus the trained guard. Counts describe permission for lively idle movement. They do not measure frames rendered on a device.

| Synthetic group | Tense windows | Eligible for lively idle before | After | Warm windows paused |
|---|---:|---:|---:|---:|
| English | 125 | 102 | 25 | 24 / 249 |
| Hindi | 36 | 35 | 10 | 1 / 33 |
| Hinglish | 36 | 34 | 12 | 4 / 33 |
| Tamil | 68 | 59 | 11 | 6 / 125 |
| Tanglish | 119 | 109 | 8 | 37 / 228 |
| Other mixed and emoji | 43 | 30 | 4 | 9 / 83 |
| Total | 427 | 369 | 70 | 81 / 751 |

Across 2,086 windows the guard paused 874. There were zero explicit joyful or loving reactions on the 427 tense windows. Warm conversations retained 211 of 217 explicit joyful or loving reactions. The 81 warm pauses include six lost explicit reactions and 75 windows that previously lacked those reactions. Tanglish over-suppression and missed Hinglish tension need attention. See `android.json` and `guard.json`.

The separate desktop policy also removed a known hop after ridicule. With the same affect model, the previous policy allowed one positive movement in 427 tense cases and the new one allowed zero. Warm positives on the 1,764-window replay fell from 303 to 290 of 648. Only 67 of 90 reserved movements matched exactly, including one nuzzle for ten mutual repairs. The experimental extra conversation classifier lost 11 correct mood predictions on replay. Its blend weight stays zero, leaving 1,210 of 1,764 moods correct. See `decisions.json` and `chat.json`.

## Threat results

The 35% figure refers to recall on English public comments. The original baseline and new classifier use the same 96,629 deduplicated Civil Comments test examples with 219 positives. Training used 164,609 Civil Comments and 7,785 Wikipedia comments including 476 additional positives. Three linear models combine character and word features. The decision threshold used validation F2 with a minimum precision based on the older validation score.

| English test | Caught | Missed | False positives | Precision | Recall | Average precision |
|---|---:|---:|---:|---:|---:|---:|
| Prior classifier | 77 | 142 | 259 | 22.9% | 35.2% | 0.216 |
| V2 classifier | 90 | 129 | 281 | 24.3% | 41.1% | 0.250 |
| Rejected high-sensitivity alternative | 134 | 85 | 752 | 15.1% | 61.2% | See calibration.json |

The second threat classifier learns from invented pairs covering direct threats and contrasts such as negation, fiction, games and third-party reports. Each family stays in one split across languages. It trained on 160 messages, selected the feature weight on 40 and was evaluated on 80. The fictional test is balanced and very small. Its 29/40 recall and seven false positives among 40 contrasts cannot be compared with English public-comment recall.

## Five language varieties

| Variety | Fictional threats caught | False flags on contrasts | Six-emotion macro F1 | Previous auxiliary macro F1 | Synthetic examples |
|---|---:|---:|---:|---:|---:|
| English | 8/8 | 2/8 | 0.553 | 0.282 | 240 |
| Hindi | 6/8 | 1/8 | 0.577 | 0.554 | 120 |
| Hinglish | 5/8 | 1/8 | 0.318 | 0.288 | 120 |
| Tamil | 4/8 | 1/8 | 0.331 | unavailable | 120 |
| Tanglish | 6/8 | 2/8 | 0.341 | unavailable | 120 |

The six labels are anger, disgust, fear, joy, sadness and surprise. An empty output means no positive label. The classifier uses frozen multilingual embeddings and 10,974 training inputs including 278 weighted fictional examples. The synthetic benchmark groups romanised and mixed Hindi or Tamil together. None of its test rows were used for fitting. Early results informed the additional training examples, so this is exploratory. Previous probes had different label coverage. Missing labels counted as absent. Hindi micro F1 fell from 0.582 to 0.569 and Hinglish from 0.363 to 0.339. Exact matches also fell in both. A single-label variant selected on 180 development examples lowered pooled test macro F1 from 0.443 to 0.420 and was rejected.

See `direct.json`, `emotion.json`, `threat.json` and `calibration.json`. The next validation needs a fresh independently labelled sample for each language with ambiguous tone, third-party distress, repair, negation, jokes, coercion and clear threats. Evaluate false positives at natural prevalence before considering any safety action.

## Running the offline scorer

Extract the full scoring kit and keep its folder structure. With Python 3.11 or newer and the packages in `requirements.txt` installed, run the following from the extracted root in PowerShell.

```powershell
"I am excited about the school trip!" | python tools/pet_training/signals/probe_v2.py
```

Use fictional examples. The scorer reads one line, checks local encoder files, prints only the model outputs and does not download or retain inputs. The public-comment flag applies only to English. The kit includes the frozen encoder, three research classifiers, the motion asset and reports. It is an inference kit. Rebuilding requires the original workspace with previous training reports and datasets.

In that workspace, the relevant scripts under `tools/pet_training/signals` are `collect_v2.py` for additional public files, `threat_v2.py`, `calibrate_v2.py`, `compare_v2.py`, `emotion_v2.py` and `export_guard.py` for training and evaluation. The last script writes the app asset. Use `probe_v2.py --verify`, `research.py --verify` and `kotlin_check.ps1` for regression checks. Public dataset collection requires network access. Scoring uses local files only.

## Sources and changes

* [Civil Comments](https://www.tensorflow.org/datasets/catalog/civil_comments) and [Jigsaw Wikipedia talk pages](https://huggingface.co/datasets/thesofakillers/jigsaw-toxic-comment-classification-challenge) supplied explicit threat annotations. The Jigsaw mirror lists [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The training subset was normalized, filtered, sampled and deduplicated.
* [Horizon Labs multilingual GoEmotions](https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual) supplied sampled Hindi machine translations and their English originals, with labels mapped to the six categories. Its card lists Apache 2.0. BRIGHTER and HinEmo attribution is in [the prior sources file](../mochi-signals/SOURCES.md).
* [CobuildX AI IndicEmotionDetX](https://huggingface.co/datasets/CobuildX-AI/IndicEmotionDetX) supplied synthetic evaluation data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Pinned additional source revisions and digests are recorded in `extra.json`.
* [Sentence Transformers multilingual MiniLM](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) supplied the unmodified quantized ONNX model and tokenizer at revision `e8f8c211226b894fcb81acc59f3b34ba3efd5f42` under Apache 2.0. The kit includes a copy of the license.

No private chats were used. Source labels and licenses vary. Review use and redistribution rights before release. The app receives only the small fictional-dialogue movement model from this experiment.
