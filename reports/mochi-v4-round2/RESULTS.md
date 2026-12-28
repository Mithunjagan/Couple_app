# Mochi V4 · Round 2

**Keep the app unchanged.** The smaller character classifier did best on the submitted reviews. It also interpreted one unresolved argument as affection. The combined model avoided that mistake but missed more conflicts in the broader development bank.

## What changed

All 52 reviewed chats matched the original IDs, languages and text. The 26 Hindi and 26 Hinglish rows represent the same 26 situations. The review changes workplace stress and exam worry from neutral to low in both languages. These four corrections also inform six equivalent English, Tamil and Tanglish labels marked **inferred**. Five Hindi wording edits clarify the coworker, driver, penalty, reassurance and rest examples. Both text versions are in [dataset.csv](dataset.csv).

The 700 rows include 52 submitted reviews, six inferred labels, 312 other pilot rows and 330 new fictional drafts. The new material consists of 55 pairs of contrasting situations, each written in three forms. There are 136 Hindi, 136 Hinglish, 134 English, 132 Tamil, 130 Tanglish, 20 mixed and 12 emoji examples. The last two groups are particularly small. Only 223 rows have four turns. The app's four-turn classifier path needs separate testing.

## Mood results

| Model | Reviewed Hindi | Reviewed Hinglish | All reviewed | Conflict recall on reviewed chats | False tension on reviewed chats | All development rows |
|---|---:|---:|---:|---:|---:|---:|
| Pilot refit | 12/26 | 17/26 | 29/52 | 16/20 | 12/32 | 524/700 |
| Character model | 24/26 | 23/26 | 47/52 | 19/20 | 2/32 | 613/700 |
| Frozen multilingual MiniLM with a trained classifier | 23/26 | 20/26 | 43/52 | 20/20 | 3/32 | 554/700 |
| Equal probability average | 25/26 | 20/26 | 45/52 | 20/20 | 3/32 | 627/700 |

Each row was scored by a model trained on the other three folds. The original 106 family assignments come from the verified Colab run. Each new pair and its translations stay together in one fold. The baseline refits only original pilot examples outside the test fold. It uses original training labels and wording. All models are evaluated on the updated wording and labels, so earlier pilot numbers used a different reference.

The split controls direct family overlap. Related subjects and phrases can still recur. All 700 texts are unique after normalization. No pair across folds exceeded 0.70 cosine similarity using character 3–5 gram TF-IDF without speaker markers. The drafts were written after seeing previous errors. These are development results, with no independent blind evaluation.

## Older regression bank

This check used the exported classifiers on 1,764 previously tested synthetic scenarios. No exact normalized training windows matched. The set includes English, Tamil, Tanglish, mixed and emoji examples, with no dedicated Hindi or Hinglish group. Empty windows default to neutral. These are raw top-label decisions before Android rules or speech thresholds.

| Model | Exact accuracy | Conflicts recognized | False tension | Scenario-defined inappropriate mood |
|---|---:|---:|---:|---:|
| Earlier V4 pilot | 66.04% | 171/308 | 128 | 14.51% |
| Character model | 63.78% | 194/308 | 128 | 14.34% |
| MiniLM classifier | 56.58% | 164/308 | 141 | 17.06% |
| Equal probability average | 62.19% | 171/308 | 108 | 13.55% |

## Animation decisions

The submission chose stillness in all 20 unresolved arguments. The simulator maps tense and neutral to stillness, low to quiet company, loving to hearts, and cheerful to a hop. With those assumptions the character classifier matched 44/52 chosen gestures, the combined approach 43/52, MiniLM 41/52 and the pilot 32/52. A separate experiment kept Mochi still on model disagreement. It avoided movement in 164/164 development conflicts but matched only 39/52 reviewed gestures and stayed still on 420/700 rows. These counts describe a simulated choice, without rendering or device tests.

The same mood and distress target can require different actions. Even perfect mood and target labels alone would match at most 48/52 submitted choices using a fixed mapping. The review prefers a gentle nuzzle for mutual repair and loneliness, hearts for ordinary affection, and quiet company during grief. The Hindi unresolved apology needs a regression case because the character classifier selected loving. Both new classifiers still incorrectly marked the Hinglish shop reassurance as tense.

**Next experiment.** Use a fresh, independently written four-turn Hindi and Hinglish evaluation set. Separate unresolved apologies from mutual repair and distinguish external distress from blaming a partner. Use the character model as the low-cost baseline. Evaluate the benefit of MiniLM at matched false-alert rates and measure memory, heat, latency and actual animation transitions on Android before proposing any replacement.

## Files and execution

The [standalone notebook](../../share/Mochi-V4/Mochi_V4_Round2_Colab.ipynb) was executed locally on CPU in a fresh Jupyter kernel. It fetches the pinned public encoder and tokenizer, verifies checksums and trains two logistic classifiers. The weights of the multilingual encoder stay frozen. Colab itself was not used in this round. The notebook includes fictional input, review choices and fold assignments. Reviewer notes are excluded.

The [research ZIP](Mochi-V4-Round2.zip) contains the exported character weights, the MiniLM classifier head, predictions, metrics and checksums. The MiniLM head needs the separate encoder and tokenizer specified in its metadata. Neither export contains calibrated expression or speech thresholds.

[Executed notebook](executed.ipynb) · [Main metrics](metrics.json) · [Previous baseline](../mochi-v4-colab-pilot/verification.json) · [Regression](regression.json) · [Simulation](reaction-simulation.json) · [Reviewed decisions](reviewed-reactions.csv)
