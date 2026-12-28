# Mochi multilingual training results

**Keep this candidate in research.** On the older replay, the selected model recognized more warm chats and made fewer false tension calls overall. It missed ten more arguments than Round 3. The desktop movement policy also suppressed nine of ten mutual repairs on the new test. The current Android app has not been changed.

## Training

The [dataset](DATASET.md) contains 1,660 fictional chat windows across 205 scenario families. The 660 additions are evenly distributed across English, Hindi, Hinglish, Tamil and Tanglish. Each language gained 132 windows. Only the previously submitted 52 reviews contain independently supplied labels. All new labels and the extra tasks on legacy examples are synthetic.

Six local CPU epochs used 1,270 training rows. The original development fold plus four new families supplied 300 rows for selection. The 90 reserved rows cover six new families. Neither the reserved data nor previous replays were used to fit weights, choose the epoch or select the blend. They are authored diagnostics. A single seed and correlated translations cannot establish performance in real relationships.

The neural model fine-tuned four MiniLM blocks and seven heads, totaling 7,120,924 trainable parameters. It pools the full conversation and preceding context separately. A second classifier uses character sequences of length two to five. Selection used a weighted mean of per-task macro F1 on development. The best model at epoch 6 combined 75% character and 25% neural probabilities, scoring 0.8640. Character alone scored 0.8113 and neural alone 0.8103. The weights were fixed before desktop testing. This score is a selection metric, not accuracy.

## Reserved conversations

| Language | Round 3 | Previous transformer | New character | New transformer | Selected blend |
|---|---:|---:|---:|---:|---:|
| English | 11 | 12 | 13 | 18 | 18 |
| Hindi | 14 | 11 | 15 | 16 | 17 |
| Hinglish | 11 | 8 | 14 | 12 | 13 |
| Tamil | 14 | 9 | 18 | 11 | 18 |
| Tanglish | 15 | 9 | 17 | 13 | 17 |
| Correct of 90 | 65 | 49 | 77 | 70 | 83 |

Each language has only 18 windows. The selected model got all three branches correct in 24 of 30 language-specific groups. Round 3 got 10 and the previous transformer got 3. Five of the seven new errors were in Hinglish. One Hindi example about missing a family member was misread as affection.

| Task | Correct before movement safeguards |
|---|---:|
| Overall mood | 83/90 |
| Distress target | 79/90 |
| Feeling | 84/90 |
| Tension state | 73/90 |
| Repair state | 78/90 |
| Movement | 79/90 |
| Speech style | 80/90 |

The movement checks brought exact matches down to 70/90. They held still on all 20 pending or rejected repair cases. They also held still on nine of ten mutual repairs, producing one nuzzle. That failure is important even when cheerful mistakes are rare.

## Earlier tests

| Measure | Round 3 | Previous transformer | Selected blend |
|---|---:|---:|---:|
| Exact mood on the earlier replay | 1,159/1,764 | 1,069/1,764 | 1,185/1,764 |
| Correctly identified arguments | 241/308 | 236/308 | 231/308 |
| False tension on non-conflicts | 150/1,342 | 215/1,342 | 145/1,342 |
| Outside stress called tense | 50/228 | 68/228 | 52/228 |
| Cheerful or loving mood during arguments | 22/308 | 21/308 | 18/308 |
| Warm mood recognized | 476/648 | 507/648 | 515/648 |
| Both branches right when only the final message changes | 15/30 | 15/30 | 18/30 |
| Both branches right when the final reply is identical | 3/20 | 2/20 | 6/20 |
| Hindi and Hinglish challenge | 38/48 | 38/48 | 39/48 |

This older replay has repeated scenarios, 44 empty windows counted as neutral and no dedicated Hindi or Hinglish group. Its 308 arguments have a tense gold label. A further 114 conflict-related cases have other moods. The non-conflict denominator excludes both sets. In the JSON, use nonconflict_false_tense for this comparison. The raw false_tense field includes conflict-related rows with other moods.

## What the desktop safeguards did

On the 308 arguments in the old replay the raw movement head proposed ten positive movements. After the checks, 283 cases were still and silent, 23 offered company and two permitted idle movement. Nineteen company decisions permitted gentle speech. Idle could still result in a lively motion if the renderer chooses one. On 648 warm cases, positive movement fell from 502 to 318. Across all seven test sets, no hearts, nuzzles or hops passed on the 427 tense windows.

The [verification script](../../tools/pet_training/context/verify_multi.py) checked all 12,150 combinations of categorical head outputs against desktop decision invariants, including opt-out and SOS. That checks code paths. It does not prove correct interpretation of all possible chats. Android rendering, language generation, actual permissions, model quantization, memory, heat, battery and real-user behavior were outside this experiment.

## Reproduction and handoff

* [Trained components](Mochi-Multitask.zip) contain the learned top layers, character weights and [run metadata](run.json). The pinned base model and tokenizer are still required. This is not an APK-ready model.
* [Training notebook](../../share/Mochi-V4/Mochi_Multitask_Colab.ipynb) embeds the exact training and development rows. The equivalent training script completed locally. The notebook passed format, compilation, data and non-training cell checks on the saved run. Colab GPU execution, browser layout and automatic downloads were not tested.
* [Per-case predictions](predictions.csv) and [metrics](evaluation.json) include 2,086 cases across seven groups. [Data checks](audit.json) include hashes and counts.
* Run the following from the repository root using the existing local Python environment. Re-running training replaces this experiment's exported files. The comparison uses earlier local research artifacts.

```powershell
$py = 'build/mochi-context-env/Scripts/python.exe'
& $py tools/pet_training/context/expanded.py
& $py tools/pet_training/context/train_multi.py
& $py tools/pet_training/context/evaluate_multi.py
& $py tools/pet_training/context/verify_multi.py
```

Further work should focus on independent reviews of conversational Hinglish, short replies, explicit requests for space and mutual repair. Use new unseen families, several seeds and a separate set for movement calibration before considering phone deployment. Keep private conversations on the device.
