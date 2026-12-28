# Continue Mochi in Claude Code

Work in D:\couple-app as the Android and on-device ML engineer. Continue from the current working tree. Implement and test the next improvement. Keep the existing app functional, preserve unrelated changes, and make no commits, pushes, installations on a phone or external uploads without explicit authorization. Start with git status and the relevant diffs. Never clean, reset or stash the user's work.

## First task

Improve how Mochi returns affection and shared joy after an ambiguous opening, while preserving calm responses to direct boundaries. Trace the English rainy-walk false pause and the eight warm endings that stayed NORMAL. Find the general cause. Never special-case a fixture, a person's name or an exact test sentence. A normal reaction can be appropriate for mild warmth. Only trigger an explicit happy or loving animation on strong evidence.

Read these files first.

* reports/mochi-v2-signals/RESULTS.md, claude-pairs.json, claude-baseline.json, claude-replay.json and android.json
* app/src/main/kotlin/app/pocketcalc/pet/LocalTone.kt, ChatMood.kt, ChatReaction.kt
* app/src/main/kotlin/app/pocketcalc/ui/PetScreen.kt and app/src/test/kotlin/app/pocketcalc/pet/LocalToneTest.kt
* tools/pet_training/signals/ClaudePairs.kt, AnimationCheck.kt, export_guard.py, movement_v2.py and kotlin_check.ps1

The existing Kotlin app uses a rule analyzer, the on-device mood classifier and a small movement guard. Claude Sonnet created ten fictional contrast pairs across English, Hindi, Hinglish, Tamil and Tanglish. Both endings share three opening messages. A last-turn boundary check increased quiet responses from 6/10 to 10/10, with 9/10 warm endings still allowed and only 1/10 explicitly joyful or loving. These known cases are regression tests. Preserve their separation from training and threshold selection.

1. Reproduce the baseline. Trace whether the problem comes from mood classification, the movement veto, chat state or the UI. Distinguish NORMAL from an actual hop or hearts. Inspect SOS, chat awareness off, stale messages, one-sided input, low energy, late night, prior arguments and interrupted animations.
2. Before changing behavior, write paired regression tests and reserve a new evaluation set with unseen scenario families in all five language varieties. Keep translations, paraphrases and spelling variants of each family together. Include real affection, teasing, quotations, sarcasm, third-party stress, negation, one-sided apologies, mutual repair and a continuing request for space. Use fictional examples only. Report counts per variety and distinguish generated from independently reviewed data.
3. Make a small reversible change. Prefer conversational context and reciprocal evidence over globally lowering thresholds. SOS always wins. A boundary must override older affection. A guessed pause cannot trigger spoken conflict, blame, a reconciliation cue, notifications or changes to care stats. A heart emoji alone cannot cancel a boundary. Check the actual animation, face, floating hearts, toys and voice paths.
4. Compare against 2,086 existing fictional windows. Baseline has zero explicit positive reactions in 427 tense windows, 70 still eligible for active idle, 211 explicit positive reactions in 751 warm windows and 81 warm pauses. Preserve quiet behavior and report any warm losses by language. Reject changes that merely shift errors from one group to another. Preserve the original reports separately before rerunning scripts that overwrite them.

## Model work after the animation checks

Keep model training separate from production integration. Read threat.json, direct.json, emotion.json, calibration.json, chat.json, extra.json and reports/mochi-signals/SOURCES.md. Inspect the existing training and evaluation code under tools/pet_training/signals. Use local resources first. No Kaggle, Colab sessions, third-party inference endpoints, paid resources or private user data. Never send real messages, logs containing messages, credentials, vault contents or device exports to Claude or any other service. Keep production chat inference fully local, optional, transient and free of raw-chat logging.

The English Civil Comments detector caught 90/219 threats with 281 false positives on 96,629 public comments. The prior result was 77/219 with 259 false positives. The separate multilingual experiment caught 29/40 invented threats and falsely flagged 7/40 contrasts. They are different tasks. Never combine their scores. The six-emotion model is also experimental. Do not wire these classifiers into alerts, SOS, partner messaging or production mood decisions. Preserve the existing V2.3 voice, prompt, shipped weights and user settings.

Audit direct threat annotations, licenses and language coverage before adding data. Sentiment, abuse and anger are different labels from threats. If resources permit, train a separate multilingual candidate in a new output directory using family-disjoint splits. Compare precision, recall, false positives per 1,000, average precision, emotion macro and micro F1, model size and CPU latency. Choose thresholds on development data only. Keep a fresh test set untouched until evaluation. Do not replace a production asset based on synthetic gains. If training is blocked, finish the local testing and dataset checks first, then explain the exact blocker.

## Verification and delivery

Run from the repo root in PowerShell. Check the local SDK and Gradle cache paths first.

```powershell
$env:PYTHONUTF8 = '1'
$env:GRADLE_USER_HOME = 'D:/android/gradle'
$env:ANDROID_HOME = 'D:/android/sdk'
& ./tools/pet_training/signals/kotlin_check.ps1
& ./gradlew.bat --offline --no-daemon --max-workers=1 "-Pkotlin.compiler.execution.strategy=in-process" :app:testDebugUnitTest --tests "app.pocketcalc.pet.LocalToneTest" --tests "app.pocketcalc.pet.ChatReactionTest"
```

For model changes also run the relevant verification scripts with build/mochi-context-env/Scripts/python.exe. Record commands, files changed, before-and-after counts, failures, rejected approaches and remaining gaps in a new report. Distinguish replayed decisions, Android compilation and testing on a physical device. Return a concise summary with links to the changes and report. Start now.
