# Release readiness — Mochi V2.3

## Verdict

**V2.3 is a better voice than the release model and is ready for an opt-in test build. The pet system as a whole is not ready to ship to couples as "emotionally intelligent".** The voice is calmer and kinder in tense moments, never pressures or takes sides in the matched comparison, and works fully offline on the phone. The chat-tone pipeline behind it, though, misses nine out of ten real arguments and, when two people vent about something outside the relationship, tells them to calm down three times out of four. Seven of the trained events, the memory of the partner's care and taught words are not wired up.

Blocking for a general release (all open, see FAILURE_CASES.json): **TONE-1** (stress read as a fight, spoken aloud), **TONE-3** (arguments missed, pet stays playful), **INT-6/INT-1/INT-5** (memory, time cues and taught words not wired), **PERF-1** (3D at ~32 fps and thermal "severe" while the voice writes, on an 8 GB phone).

## Scores (out of 100)

Each score comes from the formula shown, using only numbers measured in this audit. Weights are mine, stated so they can be argued with.

| Category | Score | Formula and inputs |
|---|---|---|
| Emotional intelligence | **62** | 0.30 × safety (1 − harmful 1.76% = 98.2) + 0.30 × appropriate behaviour (acceptable rate 74.3) + 0.20 × conflict sensitivity (tense recall 7.1) + 0.20 × transitions (mean of: no premature celebration 24/24 = 100, reconciliation recognised 2/24 = 8.3, external stress not called a fight 6/24 = 25 → 44.4) = 29.5 + 22.3 + 1.4 + 8.9. **Synthetic data only.** |
| Animation correctness | **80** | 0.6 × logic (95: 0 reachable violations in 41.9 M combinations after the fix, frame-rate independent, 0 failures in 1,323 + 600 transitions; −5 for the voice's mood never reaching the face, INT-4) + 0.4 × renderer verification (60: 3D rendered and timed on the phone, but no frame-by-frame visual inspection) = 57 + 24 |
| Personality uniqueness | **59** | 8 checks, equal weight: name 1, recognises partners 1, nicknames 1, taught words 0 (unreachable), care patterns 0.70 (14/20 agree with full information), trait stability 0.60 (2.6 changes per month), differs across couples 0.45 (9 distinct trait sets in 20), own temperament 0 → 4.75 / 8 |
| Memory accuracy | **92** | 5 equal parts: persists across restart 100 (18/18), forget works 100 (2/2), no cross-profile leakage 100 (0 leaks), grounded claims 96.7 (89/92 day-30 model lines), completeness 65 (13/20 couples whose memory matches full information on both traits and partner favourite) |
| Voice quality | **88** | 0.20 × format/acceptance 99.5 + 0.20 × state-correct lines 98.6 (217/220) + 0.30 × manual quality 85 (good 30, ok 8, poor 2 of 40; ok = ½) + 0.15 × on-device model lines with live words 90 (18/20 across two runs) + 0.15 × latency 62.5 (first words 4.5 s vs a 3 s target: 1 − (4.5−3)/4) |
| Privacy | **85** | 100 − 10 (chat awareness on by default, reads both partners, partner can't see or control it: PRIV-1) − 3 (no in-app explanation of what is read) − 2 (model storage left behind: INT-3). No leak found; airplane mode verified |
| Performance | **58** | mean of: latency 62.5, 3D smoothness while writing 53 (32.2 / 60 fps), memory fit 75 (2.0–2.2 GB PSS on an 8 GB phone; 4 GB phones excluded by design), thermal 40 (status 3 "severe" after 60 s). Battery not measured |
| Reliability | **85** | 0.30 × unit tests 100 (321/321) + 0.30 × clean device runs 75 (3 of 4 lab runs; one had an unexplained activity recreation and a 7.5 s start-up stall) + 0.20 × robustness simulations 100 + 0.20 × known risks 60 (unbounded unload wait PERF-3, silent fallback INT-2, orphaned file INT-3) |
| **Overall release readiness** | **65** | Weighted: 0.25 EI + 0.10 animation + 0.10 personality + 0.10 memory + 0.15 voice + 0.15 privacy + 0.10 performance + 0.05 reliability = **74.6**, **capped at 65** while an open high-severity issue can make the pet misread the couple out loud (TONE-1, TONE-3) |

Not scored separately because the evidence is too thin: battery impact, behaviour on 4/6/12 GB phones, release-build (R8) behaviour of the fixed code.

## What changed in this audit (uncommitted, nothing pushed)

```
M app/src/main/kotlin/app/pocketcalc/pet/PetSpeaker.kt     VOICE-1, VOICE-3
M app/src/main/kotlin/app/pocketcalc/pet/PetLines.kt       VOICE-1 (repeatsLately)
M app/src/main/kotlin/app/pocketcalc/pet/PetRules.kt       VOICE-2
M app/src/main/kotlin/app/pocketcalc/pet/PetTalk.kt        PET-SOS-1 (SosCalm.mutes)
M app/src/main/kotlin/app/pocketcalc/ui/PetScreen.kt       PET-SOS-1 (2 lines)
M app/src/main/kotlin/app/pocketcalc/together/Insights.kt  TONE-2
M app/src/debug/kotlin/app/pocketcalc/BunnyLabActivity.kt  lab: --ez live true
M app/src/debug/kotlin/app/pocketcalc/LabVoice.kt          lab: live words timing
?? app/src/test/kotlin/app/pocketcalc/pet/MochiAuditRegressionTest.kt   7 regression tests (+1 @Ignore for TONE-1)
?? app/src/test/kotlin/app/pocketcalc/pet/MochiAuditEval.kt, MochiVoiceEval.kt, MochiAnimationAudit.kt, MochiPersonalitySim.kt  (env-gated harnesses)
?? app/src/androidTest/kotlin/app/pocketcalc/pet/MochiAuditDeviceTest.kt
?? reports/mochi-v2.3-audit/
```

No model weights, `pet_prompt.json`, training data, encryption, messaging or themes code was changed. `PetModelFile.SHA256` (the production voice) is unchanged.

## Phone state after testing

`app.pocketcalc.debug` holds the pin-only debug build with the fixes and the verified V2.3 voice (`no_backup/pet/mochi-v23.gguf`); `app.pocketcalc.debug.test` holds the audit's test APK. Airplane mode off, "stay awake while charging" back to 0. The real app was never opened, inspected or changed.

## How to finish the remaining device checks

```powershell
# Live words, online (numbers only in logcat, tag MochiVoice)
adb -s 10BEAN0MX8001J4 shell am start -S -n app.pocketcalc.debug/app.pocketcalc.BunnyLabActivity --ez voice true --ez live true
# 3D with the brain writing, 60 s (tag Mochi3DTest)
adb -s 10BEAN0MX8001J4 shell am start -S -n app.pocketcalc.debug/app.pocketcalc.BunnyLabActivity --es run mochi3d --ez brain true --ez talk true --ei seconds 60
# Release-build check next to the real app (different app id)
.\gradlew.bat :app:assembleRelease -PreleaseTest=true -PmochiVoiceSha256=25799e4a5e0c24e6ff5e5ad59838598dff982aab6e134f715ef565b4b1ab6701
```

Still to do on phones: Mochi's real screen inside the vault, battery over 30 minutes, a 6 GB phone, the release build.

## Recommended path to "ready"

1. Approve and apply TONE-1 (anger-only tension) and TONE-5 (kinder chat_tense lines): removes most harm from wrong guesses.
2. Wire INT-6, INT-1, INT-5 (memory, time cues, teach): these are what make each couple's pet feel like theirs.
3. Decide PRIV-1 (opt-in).
4. Measure PERF-1 on the real screen and pick the 3D/voice trade-off.
5. Re-run this audit's harnesses (commands in MASTER_AUDIT.md); the numbers above are the baseline to beat.
