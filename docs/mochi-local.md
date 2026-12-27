# Mochi on the device

The chat setting controls both the existing rules and the new local classifier. During SOS, Mochi uses the emergency behavior. The classifier is independent of the optional voice download.

## Emotion model

`app/src/main/assets/pet/emotion-v2.bin` is the compressed JSON export of the v2 emotion notebook. Training used 240 fictional examples from 80 conversation families in English, Tamil and Tanglish. Grouped cross-validation got 191/240 correct, with 11 false tension flags and 6 missed tense examples. These are synthetic evaluation results for the classifier alone.

The existing analyzer has priority. When it has no answer, Mochi can score the last four nonblank text messages from the last hour. Both speakers must be present. A turn longer than 512 UTF-16 units skips this extra step. The label must be non-neutral with a softmax score of at least 0.60, or 0.70 for tension. These are conservative heuristics. The scores have no real-world calibration.

The analyzer gives the voice a single mood label. Raw turns stay in memory during analysis. A classifier-only prediction cannot trigger a spoken fight or reconciliation event. When weights are unavailable, the app keeps using its original rules.

## Optional voice build

A standard build keeps the release model and download settings. To include a verified experimental voice, supply its absolute path and the lowercase SHA-256 recorded by the trusted training run. The build copies only this file, verifies the copy, and packages it as `mochi-v23.gguf`. Keep model files, adapters and notebook logs outside Git.

```powershell
.\gradlew.bat :app:assembleDebug "-PmochiVoice=$gguf" "-PmochiVoiceSha256=$sha256"
```

For a smaller follow-up build that can reuse the installed candidate, supply the same digest alone. Omitting both options switches back to the original model. The two voices have separate private files. A failed verification or load falls back to the release path.

## Checks

```powershell
.\gradlew.bat :app:testDebugUnitTest
python tools/check_mochi_clips.py
```

The tests cover example probabilities, input boundaries, fallback behavior, model installation, animation rules, motion and clip transitions. Check the rendered results and memory use on a phone before distributing an experimental build.
