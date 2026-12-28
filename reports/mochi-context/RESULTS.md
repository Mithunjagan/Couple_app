# Mochi context experiment

**Keep the current app unchanged.** The larger model improved warm-chat recognition but raised more false alarms and struggled when identical replies followed different situations. Another identical Colab run would not address the missing supervision.

## What changed

The previous character classifier was inexpensive to run offline. Its inputs describe short character sequences. Round 4 adjusted decisions after classification. It reduced conflicts left in normal mode from 106 to 44 while explicitly identifying only 66 of 308 arguments. These are desktop decision states.

This experiment fine-tuned the top four blocks of [multilingual MiniLM](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42) and two prediction heads, totaling 7,105,544 trainable parameters. It uses relative speaker markers, turn boundaries, and pooled representations of both the conversation and last message. A paired loss encourages different moods for related examples with contrasting labels. The auxiliary head learns who or what the distress concerns only where a submitted annotation exists.

All 1,000 examples were fictional. Families and translations stayed together. Folds 0–2 supplied 760 training rows. Fold 3 supplied 240 development rows. Only 40 training rows had a reviewed target, with 16 partner, 12 external and 12 none. The auxiliary head got 10 of 12 reviewed development targets right. Those 12 rows represent six scenarios translated to Hindi and Hinglish. This is too little evidence for deployment.

One local CPU run completed seven epochs. Development macro F1 selected epoch 5 at 0.85657. It got 205 of 240 moods correct versus 215 for the character model trained on the same 760 rows. The separate Round 3 export used all 1,000 rows and was excluded from development comparisons.

## Raw mood predictions

| Fictional test | Character, same 760 | Round 3, full 1,000 | Context, 760 |
|---|---:|---:|---:|
| Exact mood on older replay | 1,113/1,764 | 1,159/1,764 | 1,069/1,764 |
| Arguments identified | 233/308 | 241/308 | 236/308 |
| Non-conflicts called tense | 135/1,342 | 150/1,342 | 215/1,342 |
| Outside stress called tense | 53/228 | 50/228 | 68/228 |
| Loving or cheerful during arguments | 28/308 | 22/308 | 21/308 |
| Warmth recognized | 457/648 | 476/648 | 507/648 |
| Prior Hindi and Hinglish challenge | 38/48 | 38/48 | 38/48 |
| Both endings right when only the last message changes | 12/30 | 15/30 | 15/30 |
| Both situations right given the same last reply | 2/20 | 3/20 | 2/20 |

The 308 arguments have gold mood tense. Another 114 cases are marked conflict-related with a neutral or low mood and are excluded from the non-conflict denominator. Across all 422 conflict-related cases, Round 3 made 29 positive guesses and Context made 25. In metrics.json, false_tense includes all non-tense gold moods, while nonconflict_false_tense excludes the 114 related cases.

The earlier replay contains 44 empty windows assigned neutral and 1,490 distinct nonempty texts. Counting each distinct nonempty text once gives 955 correct for Round 3 and 880 for Context. Its language mix lacks dedicated Hindi and Hinglish groups. The outside-stress subset includes external anger, exam stress and work distress. All 228 were labeled neutral in the replay. Submitted labels for 18 external-distress examples in the original data were split between 12 low and 6 neutral. That difference makes mood alone a poor specification of the desired reaction.

The two new tests represent ten authored scenarios in five language varieties. They were never included in model training or checkpoint selection. Both rows in a pair must be correct. When only the last message changed, Context got 44/60 individual rows correct. When only earlier context changed it got 16/40. Feeding the same model just the last reply got 10/40 and zero complete pairs on the latter test. This is a diagnostic, not an independently trained baseline.

| New tests, individual rows | Round 3 | Context |
|---|---:|---:|
| English | 13/20 | 14/20 |
| Hindi | 14/20 | 14/20 |
| Hinglish | 13/20 | 9/20 |
| Tamil | 12/20 | 11/20 |
| Tanglish | 11/20 | 12/20 |

The tests are small, correlated and not independently reviewed. One seed cannot establish a general performance difference. These figures measure raw classification. The Android decision code, rendered bunny, voice generation, power use and phone thermals were outside this experiment.

## Next decision

1. Have fluent independent reviewers separate distress target, relationship state, current feeling, movement and permission to speak. The [review sheets](../../share/Mochi-V4/Context-review/README.md) hide model predictions. Build additional fictional cases with identical replies, changes in who is speaking and multi-turn repairs. Reserve newly authored families for a blind test.
2. Train on those separate targets. Compare multiple seeds on identical splits. Require improvements in both sides of matched cases and check false alarms, joyful mistakes during conflict and lost warmth by language before selecting any replacement.
3. Only after those tests, evaluate a compact quantized candidate on the phone. Verify opt-out, SOS, timeouts, mutual repair and animation transitions. Keep personal style preferences on the device. This experiment contains no personal memory or live chat integration.

## Reproduction

The [portable notebook](../../share/Mochi-V4/Mochi_Context_Colab.ipynb) includes only the original fictional rows and training code. Its code cells ran sequentially on Windows with Python 3.11, Torch 2.8.0, Transformers 4.57.6 and Tokenizers 0.22.2. Colab GPU installation, browser rendering and automatic downloads were not tested. The local run used the pinned public base weights. The ZIP contains only updated layers and metadata, so the base remains necessary.

From the repository root, rebuild with `python tools/pet_training/context/prepare.py`. Run the notebook from `build/mochi-v4-run` to use the local cache. Run `python tools/pet_training/context/evaluate.py path/to/Mochi-Context.zip` to regenerate [metrics](metrics.json) and [row-level predictions](predictions.csv). The evaluator also needs NumPy, scikit-learn, nbformat and the prior Round 3 artifacts. Use `python tools/pet_training/context/verify.py` for the local run. It checks the archive, selection, updates to all four blocks, probabilities, confusion matrices and pair scores.
