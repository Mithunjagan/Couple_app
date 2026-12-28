# Mochi V2.4 local evaluation

**Keep this as a debug build.** The tendency to speak up when the couple is venting about something else fell sharply. The packaged classifier and rules still miss 265 of 308 fictional conflicts. That leaves a real risk of cheerful animation during arguments. Emotion V3 remains an experiment.

## What was compared

The baseline comes from the [V2.3 audit after its regression fixes](../mochi-v2.3-audit/after/data/emotion_metrics.json). V2.4 uses the same emotion weights with updated context rules. The experiment runs the new V3 weights in the same Kotlin pipeline with its own expression thresholds. All three use the same 1,843 fictional windows across 145 families. The main comparison excludes 60 opt-out and 19 SOS controls. There were also 108 multi-step timelines.

| On 1,764 scored windows | Baseline | Debug APK | V3 experiment |
|---|---:|---:|---:|
| Exact mood match | 47.22% | 50.11% | 62.87% |
| Macro F1 | 0.3866 | 0.4165 | 0.6089 |
| In an allowed mood for this scenario | 74.32% | 77.21% | 85.49% |
| In a mood marked inappropriate | 31 | 1 | 62 |
| Neutral response | 81.69% | 82.20% | 60.83% |
| Conflicts identified out of 308 | 22 | 43 | 123 |
| False tension labels | 31 | 1 | 24 |
| Spoken tension cues selected | 53 | 5 | 5 |
| False spoken tension cues | 31 | 0 | 0 |
| External stress timelines selecting tension out of 24 | 18 | 0 | 0 |
| Reconciliations recognized out of 24 | 2 | 2 | 2 |

The speech numbers measure event selection. They do not count rendered voice lines. Most conflicts received no spoken cue. The inappropriate label count uses the scenario authors' lists of unacceptable moods. It cannot establish how a real person would feel. The scenarios were available during development and include related variants. A new, independently labeled blind set is needed before any release decision.

| Exact match | Baseline | Debug APK | V3 experiment |
|---|---:|---:|---:|
| English | 48.38% | 52.09% | 63.68% |
| Tamil | 38.14% | 39.86% | 58.42% |
| Tanglish | 47.58% | 50.16% | 61.45% |
| Mixed | 50.00% | 53.98% | 68.75% |
| Emoji | 86.67% | 83.33% | 83.33% |

## Training and promotion decision

Trained a character TF-IDF and logistic regression model locally using 240 existing fictional windows and 78 additional ones. Each of the 106 families includes English, Tamil and Tanglish versions. The translations have not been independently reviewed. Four grouped folds kept each family together. Out-of-fold predictions gave 272/318 correct and macro F1 0.8489. The same predictions informed per-label confidence thresholds, so those results cannot establish the precision of the thresholds in use.

With the classifiers alone always choosing their top label, V2 scored 63.61% and V3 scored 66.10%. Raw false tension increased from 94 to 115. Zero exact normalized training windows matched the scored bank. Similar situations and individual phrases can still overlap. Kotlin and Python raw labels agreed on 1,720/1,720 comparable windows for each model. The local standalone notebook reproduced the exact V3 binary using scikit-learn 1.9.1.

**Reason for withholding V3** — the guarded candidate produced 62 inappropriate labels, including 24 false tension labels. The selected debug configuration had one inappropriate label. A higher overall score does not resolve that regression. The V2.3 voice weights were left intact. No real chats or cloud training were used.

## App changes and boundaries

- Chat awareness starts disabled unless this vault has an explicit on value. Earlier versions used an absent key for both default and on, so previous users need to opt in again. The agreement dialog is local. It does not independently verify the other partner's consent. The analyzer reads up to 80 recent messages within an hour on this phone and passes a mood label to the local voice. Personalization uses vault memory and explicitly taught words. There is no automatic weight training on conversations.
- Stress alone cannot trigger a spoken fight cue. Mutual, directed evidence is required. Uncertain tension can quiet movement. Fallback lines offer company without blaming either person. The screen checks for obsolete chat cues when selecting and showing a reply. The cooldown survives screen changes in the same unlocked vault.
- Morning and night greetings, return after a week, hunger, sleep, incoming messages and partner presence have event paths. Timing, user settings and current state can suppress them. The pet menu supports teaching and removing short words. Shared care now reaches memory after a successful write even with the pet screen closed. There is no historical backfill.
- Android 10 and newer check for severe thermal status before generating and while streaming. Native model disposal waits for active writers without blocking the worker. This does not demonstrate a reduction in heat or memory use.

## Tests and limits

- Debug Gradle build succeeded. 327 tests passed and 2 optional server trials were skipped (`BigBrainTrial` and `MochiVoiceEval`). No failures. The APK passed ZIP integrity and Android v2 signature checks. The stored voice SHA-256 and compiled pin match the requested V2.3 file. The packaged mood asset matches the original V2 export. V3 is outside the APK. The default build's voice selection remains unchanged.
- The opt-out controls had zero chat-based reactions in 60 cases. All 19 SOS controls took the SOS path. The test harness checks the selection logic. No device instrumentation was run in this round.
- Ten fresh CPU generations with the pinned V2.3 voice used constrained decoding and synthetic inputs. Six passed the final checks. The checks rejected one invented hunger claim and three direct instructions to read a message. The same ten raw outputs passed 9/10 before the added command filter. Both tense examples passed, with nuzzle and look-around respectively. See the [fresh examples](data/voice-fresh.json) and [earlier filter](data/voice-before-filter.json).
- A separate [text replay](data/voice-replay.json) checked the first attempt from each of 220 previous V2.3 examples. Of those, 194 passed, 13 failed grounding, 10 failed the wording rules and 3 contradicted the state. This replay used the original input state with empty recent and disliked lists. It excludes retries, fallback, animation and streaming. Extra rejections may increase latency or fallback use. The command filter covers specific English patterns and cannot eliminate every form of pressure.
- The 30-day simulation exercised 20 fictional couples. Memory matched the complete care log on 568/568 active daily checks. One simulated couple had no partner care. This exercises the memory callback directly. It does not validate real two-phone delivery.
- The animation harness enumerated 41,932,800 inputs. It flags 80,640 contradictory combinations where a forced reconciliation and tense chat coincide. The lower-level path can produce a cheerful line even when motion resolves to a nuzzle. The screen now rejects that pairing, with a regression test for the guard. The harness bypasses that screen and the count remains visible. All six 3D clips had motion, and 600 simulated clip transitions had zero failures. This does not validate every rendered frame or live interaction.
- No installation, phone or account changes, production build, battery or thermal measurement, network capture, live vault test, commit or push was performed in this round.

## Next model evaluation

Freeze a separate test set before the next training run. Include matching pairs that differ only in who caused the stress, one-sided complaints, apologies without resolution, indirect conflict, mixed-script negation, emoji and affectionate teasing. Have independent Tamil and Tanglish speakers review labels and allow ambiguity. Compare per-language recall and inappropriate reactions at the same false-alert budget. Keep the option to abstain. Measure results on the full app path including movement, wording and opt-out, then test battery, memory and frame time on real devices.

[Machine-readable summary](summary.json) · [APK metadata](apk.json) · [Training](candidate/training.json) · [Raw classifier comparison](candidate/evaluation.json) · [Packaged pipeline](data/emotion_metrics.json) · [V3 pipeline](candidate/data/emotion_metrics.json) · [Animation matrix](ANIMATION_MATRIX.csv) · [Motion dynamics](data/anim_dynamics.json)
