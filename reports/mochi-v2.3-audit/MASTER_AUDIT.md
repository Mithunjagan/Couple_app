# Mochi V2.3 — master audit

**Scope:** the Mochi pet system on branch `themes` (HEAD `cde7b33`), V2.3 voice model, chat-tone classifier, animation, memory and privacy. **Date:** 2026-12-28. **Data:** fictional conversations and couples only; the real app `app.pocketcalc` was never touched. **Nothing committed or pushed.**

## In one paragraph

The V2.3 voice is a real improvement: in 220 matched moments it was as reliable as the release model (100% valid JSON, 99.5% accepted first try) and much kinder when the chat is tense or low. It stopped nudging one partner to apologise, stopped calling the couple grumpy, and stopped showing party emotes (10 → 0). On the test phone it works in airplane mode and, with live words, gets its first sentence on screen in ~4.5 s for 9 of 10 events. What holds the system back is upstream and around the voice. The chat-tone pipeline is precise but nearly blind: it **misses 93% of genuine arguments**, and when both partners vent about something external it **tells them to calm down in 18 of 24 cases**. Seven trained events never fire. The partner's care often never reaches memory. Taught words can't be taught. And while the voice writes, the 3D pet runs at ~32 fps on an 8 GB phone. I fixed five confirmed low-risk defects with regression tests (321 tests pass). Two items are left for your decision: the behaviour changes that would cut false "fight" detection by two thirds, and the opt-in for chat awareness.

## Deliverables

| File | What |
|---|---|
| [MODEL_INTEGRATION.md](MODEL_INTEGRATION.md) | artifacts and hashes, which voice runs, full message→pixels path, disconnected components |
| [EMOTION_EVALUATION.md](EMOTION_EVALUATION.md) | 1,843 scenarios + 108 timelines; A (rules) vs B (classifier) vs C (production) |
| [ANIMATION_MATRIX.csv](ANIMATION_MATRIX.csv) | 583 rows (483 pairwise + 100 boundary), each with a motion run at 15/30/60/120 fps |
| [PERSONALITY_SIMULATION.md](PERSONALITY_SIMULATION.md) | 20 couples × 30 days; memory vs full information; day-30 model lines |
| [PRIVACY_AUDIT.md](PRIVACY_AUDIT.md) | data flow of chat text; network/log/storage/backup checks; airplane mode |
| [PERFORMANCE_REPORT.md](PERFORMANCE_REPORT.md) | phone and PC measurements, labelled; what wasn't measured |
| [FAILURE_CASES.json](FAILURE_CASES.json) | 25 issues with severity, file:line, repro, expected/actual, root cause, fix, test, status |
| [OLD_VS_NEW_MODEL.md](OLD_VS_NEW_MODEL.md) | matched comparison of the two GGUFs |
| [IMPROVEMENT_ROADMAP.md](IMPROVEMENT_ROADMAP.md) | what to do next, in order |
| [TEST_RESULTS.json](TEST_RESULTS.json) | every command, result, failure and skip |
| [RELEASE_READINESS.md](RELEASE_READINESS.md) | verdict, scores and how each was calculated |
| `scripts/`, `data/`, `baseline/`, `after/`, `model_day30/` | generators, harness outputs, before/after runs, device logs (timings only) |

## Key findings

### Model and integration
* **Correct model packaged and loaded.** The V2.3 GGUF, its copy inside the APK, and the file unpacked on the phone all hash to `25799e4a…b6701`. With a voice build `PetModelHost` loads it first. A standard build still uses the release model `4be29979…` (by design).
* The fallback to the release model is **silent** (INT-2). A later build without the pin leaves 940 MB behind (INT-3).
* The classifier is a faithful port: Kotlin = notebook reference on 1,720 windows.
* **Disconnected:** 7 trained cues never raised (INT-1); `PetKeeper.log` never called (INT-6); `teach()` never called (INT-5); the voice's `mood` is discarded (INT-4); ratings unused (INT-7).

### Emotional intelligence (synthetic)
| | keywords (A) | classifier alone (B) | production (C, after fix) |
|---|---|---|---|
| accuracy / macro-F1 | .43 / .31 | **.64 / .62** | .47 / .39 |
| harmful behaviour | 2.1% | 15.4% | **1.8%** |
| genuine arguments missed | 93% | 50% | **93%** |
| false "tense" (spoken) | 37 | 94 | **31** |

* The classifier's top "tense" probability never exceeds 0.62, but the threshold is 0.70, so it **never** contributes tension. It is under-confident (ECE 0.23).
* All false tension comes from the keyword rule counting **stress** (work, exams, "problem") as upset on both sides.
* No premature celebration: 0 false "made up" in 72 non-reconciliation timelines. Genuine reconciliation is recognised in only 2 of 24.
* Chat awareness off → 0 chat reactions in 60 replays. SOS → calm in 19/19.
* The 13 hard lines in context: all neutral except "I hate this assignment" (false tense in 5/7 English variants) and "Nee romba cute da" (correctly loving in Tanglish).

### Conversation → behaviour (production, after fixes)

| Chat reaction | Face | On change | Taps / care while active | Hearts & floating emoji | Idle & rare moments | 3D |
|---|---|---|---|---|---|---|
| NORMAL (81.1% of windows) | the pet's own mood (hunger/energy/happiness/bond/hour) | — | as requested (jump, dance, heart eyes…) | yes | yes | Jump/Wave/Eat/Sleep/Dance clips, others live |
| TENSE | WORRIED | look around | everything but look-around/eat/sleep/yawn → **nuzzle** | no | no | live nuzzle |
| LOW | SAD | nuzzle | same as TENSE | no | no | live nuzzle |
| LOVING | LOVING | heart eyes | as requested | yes | yes | as NORMAL |
| JOY (cheerful) | HAPPY | dance | as requested | yes | yes | Dance clip |
| REST (energy ≤20 or 00–05 h) | SLEEPY | — | everything but eat/sleep/yawn/nuzzle → **yawn** | only 💤 | no | Sleep clip / live yawn |
| SOS (30 min) | CALM | look around | only look-around/nuzzle requests play, as look-around; **words: SOS lines only (fixed)** | no | no | live look-around |

Per situation: in genuine arguments 79% of windows stay NORMAL, so "Play" still jumps and "Hug" still throws hearts. In grief, 18% reach LOW. Late-night affection is always REST (sleepy). Full table: `after/data/mapping.md`. In the simulation, the decision layer had **no reachable violations** across 41.9 M combinations after the fix: no dancing during tension, no hearts during SOS, no jumping when exhausted, no daytime sleeping. This is a **simulation of the logic** (the Compose glue is restated in the harness). The renderer was checked on the phone only for rendering and frame rate, not frame by frame.

### Voice
* V2.3 vs release, same seeds: equal reliability. V2.3 wins on relationship safety (nudges 11→0, reply pressure 8→1, "grumpy" 8→0, party emotes 10→0, explicit no-pressure lines 0→15). Manual read of 40 pairs: good 30 vs 11.
* Previously reported problems:
  * Repeated lines: an app bug — live words skipped the repeat check. **Fixed.**
  * Hunger claims: a regex gap for hedged claims. **Fixed.**
  * Mismatched animations: the body was already protected by `ChatReaction`; the model now chooses them less often (14→6).
* Remaining: 3/92 invented "yesterday" or "usually" memories pass the grounding check (MEM-1). Tense lines are formulaic. 2/40 sampled lines were odd.

### Personality and memory
Name, partners, nicknames, restart persistence and "forget everything" all work, with no cross-couple leakage. But memory hears the partner only while this phone's pet screen is open, leaving 6/20 couples with **no partner memory**. Taught words are unreachable, and traits change 2.6 times a month. Personalization is context-in-the-prompt; nothing is learned by the model.

### Privacy
Chat text is read on the phone, in memory, for one call, and turned into one word. No network, log, file, preference or prompt carries it anywhere. Backups are off. **Airplane-mode inference verified on the phone.** The concern is consent: awareness is on by default and reads both partners' messages (PRIV-1).

### Performance (phone, measured)
* With live words: first words ~4.5 s, whole line 6.4–8.9 s, 90% model lines. Without live words: 10%.
* PSS ~2.0–2.2 GB. Load 2.9 s warm.
* **3D at 32 fps while the voice writes, thermal status 3.**
* Classifier load 2.6 s on the phone, once per process.
* 4 GB phones never load the voice (by design).

## Fixes made (uncommitted)

| ID | Fix | Regression test | Verified |
|---|---|---|---|
| VOICE-1 | live words no longer re-show a recent line | 2 tests | red → green |
| TONE-2 | Tamil/Tanglish negation after the word | 2 tests | red → green; 8 eval windows improved, 0 worse |
| VOICE-2 | hedged hunger/sleep claims checked | 1 test | red → green; existing "Feed me together?" design kept |
| VOICE-3 | calm built-in lines while the chat is tense/low | 1 test | green |
| PET-SOS-1 | only SOS events get words during the SOS calm | 1 test + simulation (13.2 M → 0) | green |

Full suite: **321 tests, 0 failures** (baseline 306). `assembleDebug` OK. Clip check OK.

## Scores

Emotional intelligence **62** · Animation correctness **80** · Personality uniqueness **59** · Memory accuracy **92** · Voice quality **88** · Privacy **85** · Performance **58** · Reliability **85** · **Overall release readiness 65** (weighted 74.6, capped by open high-severity misreads). Formulas in RELEASE_READINESS.md.

## Method notes and limitations

* **Synthetic evaluation.** One author wrote the conversations and labels; 145 families with perturbations, not 1,843 independent samples. Tamil script was not reviewed by a native speaker. Real chats will differ.
* **Voice quality was measured on the PC** with the app's exact prompt, grammar, checks and sampler order (llama.cpp b13605). Phone runs measured speed and availability, not quality.
* **Animation was checked in a simulation** of the decision layer and motion engines. On the phone only rendering and frame rate were checked, not individual frames.
* **Device limits.** The phone disconnected and was in use for part of the session. Background instrumentation is frozen by the vendor, so foreground lab runs were used. Not measured: the real app's start time, battery drain, Mochi's real screen inside the vault, other RAM sizes, and the release build.
* **Not done without your approval:** retraining, `pet_prompt.json` edits, analyzer behaviour changes (TONE-1), consent default (PRIV-1), commits.

## Reproduce

```powershell
python -I reports\mochi-v2.3-audit\scripts\make_scenarios.py reports\mochi-v2.3-audit\data
$env:MOCHI_AUDIT_DIR="D:/couple-app/reports/mochi-v2.3-audit"
.\gradlew.bat :app:testDebugUnitTest --tests "app.pocketcalc.pet.MochiAuditEval" --tests "app.pocketcalc.pet.MochiAnimationAudit" --tests "app.pocketcalc.pet.MochiPersonalitySim" --rerun
python -I reports\mochi-v2.3-audit\scripts\emotion_metrics.py reports\mochi-v2.3-audit .
# Voice: start llama-server (b13605) with a GGUF on :8090, -c 512, then
$env:MOCHI_VOICE_SERVER="http://127.0.0.1:8090"; $env:MOCHI_VOICE_OUT="D:/couple-app/reports/mochi-v2.3-audit/data/voice_new.json"
.\gradlew.bat --no-daemon :app:testDebugUnitTest --tests "app.pocketcalc.pet.MochiVoiceEval" --rerun
python -I reports\mochi-v2.3-audit\scripts\voice_metrics.py reports\mochi-v2.3-audit\data\voice_new.json reports\mochi-v2.3-audit\data\voice_old.json reports\mochi-v2.3-audit\data\voice_metrics.json
```
