# Mochi Android release candidate

**Ready for physical-device testing. Public rollout is on hold.** This build passed signing, installation and local regression checks. No evidence yet establishes reliable emergency detection or sustained physical-device performance.

The [signed APK](../../share/Mochi-RC/Mochi-0.3.0-25c45e5f.apk) is 1,021,018,819 bytes. Its application ID is `app.pocketcalc`. The version remains 0.3.0, code 3, matching the previous local APK. Allocate a new version code before distributing as a new update. No publishing or installation on a user's phone occurred.

## Build and privacy

* Gradle completed the offline release build with resource shrinking, R8 and release lint. The signature matches the previous APK. The alignment check passed. The independent [package check](package.json) verified the packaged V2.3 GGUF, original tone model, new expression and movement guard, prompt and bunny asset. The [SHA-256 file](../../share/Mochi-RC/SHA256.txt) identifies the exact copy.
* The clean Android 14 x86_64 emulator installed the signed APK and launched MainActivity in 3,065 ms on a cold start. The process stayed alive and the activity resumed. This is an entry-screen smoke test. No private vault or paired device was used.
* Chat awareness requires a local opt-in. The guard handles recent non-media text in memory and emits a temporary expression. Ordinary voice lines are suppressed during a pause. SOS takes precedence. The voice host now avoids starting generation at severe heat on supported devices and checks during streaming. The physical effect is unmeasured.
* The five-language threat and six-emotion research models remain outside the APK. Nothing in this change sends messages, creates a threat alert or uploads private chat text.

## Measurements

The 316,348-byte guard shares 18,000 character features between the pause model and a new expression classifier. [Training](guard.json) used 1,420 fictional windows. The extra classifier made 33 correct high-confidence selections on 300 development windows during threshold selection. This is not an independent accuracy estimate.

| Check | Result |
|---|---|
| Debug suite during development | 328 passed, 9 optional checks skipped, 0 failed. The final stale-message fix was checked separately against release classes. |
| Full release unit suite after the last fix | 328 passed, 9 skipped, 0 failed. The skipped list is recorded in package.json. The motion and personality suites ran separately. |
| 30-day fictional personality simulation | All 19 profiles with partner care had partner events in memory. The remaining profile had no partner care by design. All 18 tested restarts and both memory resets passed. The 100 day-30 replies used built-in fallback lines, so these results do not validate generated voice quality. |
| Release Kotlin checks | 12 focused tests and 2 motion tests passed against compiled release classes before shrinking. |
| [Decision matrix](release-motion/data/anim_decisions.json) | 50,319,360 simulated combinations with zero flagged rule violations. The harness checks chat-cue eligibility before rendering and includes PAUSE. |
| [Movement simulation](release-motion/data/anim_dynamics.json) | 1,323 interruptions with zero failures, 593 sampled animation rows with no flagged violations. The six GLB clips passed the keyframe check. These tests do not verify rendered pixels. |
| [Replay](android14/replay.json) | 2,086 fictional windows. Explicit celebrations in 0/427 tense windows. Normal idle movement was still possible in 70/427. Correct explicit warm reactions rose from 211 to 215 of 751. Warm pauses increased from 81 to 111. |
| [Claude pairs](android14/claude-pairs.json) | All 10 stop endings quiet, all 10 warm endings allowed. Two warm endings triggered explicit joy or affection. |
| [Additional contrast pairs](android14/contrast.json) | All 10 boundaries quiet and all 10 explicit warm replies expressive. |
| [Abrupt topic shifts](android14/shift.json) | 40 fictional threats after laughter and the same 40 after affection. The guard paused on 80/80 threats and 80/80 comparison endings. This checks stale celebration suppression only. It did not distinguish threats from controls. |

The four Android 14 reports matched the corresponding JVM reports exactly. The Android runtime replays used a separate test harness built from unminified release classes with the same assets. They did not automate the signed app's vault screen. The large matrix checks response rules given an input state, not whether text classification finds that state. Replays are repeated synthetic diagnostics. Earlier iterations informed the changes.

## Remaining gates

1. Exercise the full paired flow with fictional messages on physical ARM64 phones. Measure low-memory fallback, frame rate, battery and temperature over sustained 3D play with V2.3. Test opt-out during generation, SOS interruption, background resume and the signed upgrade path.
2. Independently review multilingual examples for both missed tension and unnecessary silence. Improve warm recall without reintroducing stale celebrations. Keep direct threat detection disabled. The prior English public-comment test measured only 41.1% recall and 24.3% precision.
3. Assign a fresh version code for distribution, then repeat package, signing and device checks on that exact artifact.
