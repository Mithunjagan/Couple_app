# Performance and stability

Every number says where it was measured. **PC** = this audit PC (12 logical cores, 7.3 GB RAM, Windows 11, llama.cpp b13605 `llama-server`, 6 threads, ctx 512, the app's sampler order). **Phone** = vivo V2422 test phone (Snapdragon 695, 8 GB, Android 16), `app.pocketcalc.debug` only. Nothing here is a simulated estimate presented as a measurement; estimates are labelled.

## 1. Measured

### Voice model on the phone (V2.3, real `PetModelHost` → `PetTalk` path, Bunny lab, 3D view running)

| Item | Value | Source |
|---|---|---|
| Lab activity cold start | 3.3 s to first frame (`Displayed … +3s325ms`) — debug build, right after an in-place install | logcat 09:23:06 |
| First-ever voice setup + load | brain ready ≈14 s after process start, **including** copying 986 MB out of the APK and SHA-256-checking it (`BundledVoice.prepare`) | logcat: process 09:23:02.8, first event ≈09:23:17.2 |
| 10 replies, **without** live words (the whole line must arrive within 7 s) | **1 model line (6.97 s), 9 built-in lines (timeout at 7.0 s)**; avg 7.02 s; total 85.4 s | `MochiVoice` 09:23:24–09:24:42 |
| **10 replies with live words** (as Mochi's real screen shows them), online | **9 model, 1 built-in** (the first, which also reads the system prompt). First words 4.0–5.0 s (avg 4.45 s after the first); **whole line 6.6–8.1 s** | `MochiVoice` 10:12:10–10:13:37, fixed debug build |
| **Same, in airplane mode** (no active network, ping fails before and during) | **9 model, 1 built-in** (the last, 7.13 s). First words 3.7–6.0 s (avg 4.54 s); whole line 6.4–8.9 s | `MochiVoice` 10:27:28–10:28:49 |
| Memory with V2.3 loaded | **PSS 2.03–2.07 GB** (native heap ≈1.0–1.1 GB, graphics 43–78 MB); 2.17–2.22 GB after 60 s of 3D + talking; RSS 2.33 GB | `dumpsys meminfo`, `Mochi3DTest` |
| Voice load (warm page cache) | **2.94 s** to loaded | `Mochi3DTest` 10:14:29 |
| 3D while the brain writes back to back (worst case, 60 s) | **avg 32.2 fps** (lowest second 27, highest 49), 94 frames >34 ms of 1,949, worst gap 100.5 ms, CPU 3.2 ms/frame, GPU 20.8 ms/frame, 9 replies | `Mochi3DTest` 10:15:35 |
| Thermal after the 3D run | thermal status **3 (severe)**, CPU0 59.4 °C, battery 34.7 °C (phone had been in use before) | `dumpsys thermalservice` |
| 3D load | read 42 ms, Filament + parse 144 ms, textures 247 ms, first frame 357 ms | `Mochi3DTest` |
| Chat-tone classifier on the phone | cold load **2.6 s**, first scoring 16 ms (incl. JIT); background instrumentation, so possibly inflated | `MochiAuditDeviceTest` |
| Lab cold start right after an install (debug) | first frame +3.3 s; one run showed a 7.5 s main-thread stall (454 skipped frames) and a 1.66 s frame at 3D start | logcat |

**Conclusion (measured):** on an 8 GB Snapdragon 695 the V2.3 voice works fully offline and, with live words, gets its first sentence on screen in ~4–5 s for ~90% of events; whole lines take 6.5–9 s. Without live words it would almost never make the 7 s budget. While the brain writes, the 3D pet drops to ~32 fps and the phone heats up quickly.

### Voice model on the PC (both GGUFs, 220 matched moments each)

| | V2.3 | previous |
|---|---|---|
| prompt tokens (median) | 99 | 102 |
| prompt processing p50 | 685 ms (≈145 tok/s) | 664 ms |
| first token p50 / p95 | 746 / 974 ms | 722 / 890 ms |
| total reply p50 / p95 | 2.76 / 3.82 s | 2.90 / 3.72 s |
| generation p50 | 17.2 tok/s | 16.9 tok/s |
| reply tokens (median) | 35 | 38 |
| timeouts / server errors | 0 / 0 | 0 / 0 |

Same architecture and quantisation, so speed is the same within noise; V2.3 writes slightly shorter replies (52 vs 58 characters on average).

### Chat-tone classifier (PC JVM, `MochiAuditEval.timing`)

| Item | Value |
|---|---|
| Load + parse of `emotion-v2.bin` | 393 ms cold, 96–146 ms warm (5 runs) |
| Retained heap | ≈2.8 MB |
| Scoring one window | 0.09 ms |

Estimate (not measured): 3–5× slower on the phone → ~1–2 s once per process on `Dispatchers.IO`; scoring is negligible. It runs only while Mochi's screen is open (on open, on each event, every 30 s).

### Animation engine (JVM simulation, `MochiAnimationAudit.dynamics`)

| Check | Result |
|---|---|
| Frame-rate independence (15/30/60/120 fps, all 21 moves, sampled at shared instants) | max difference 0.16 px of a ~900 px figure — effectively identical (fixed 1/120 s step with accumulator) |
| Every move returns to rest | yes, within its duration + ≤0.05 s |
| 1,323 interruption pairs (every move cut by every move at 50/200/500 ms) | 0 failures; largest one-frame jump after a cut 1.8 px (no teleport) |
| Event storm (60 moves 80 ms apart) | finite, back to rest 1.3 s after the last |
| 3D clips (600 transitions over 4 frame rates + 80-event storm) | 0 failures; back to Idle 5.9 s after the storm |
| Reduced motion | no movement (lift change 0) |

On the phone with V2.3 writing: 32 fps (above). Historic for comparison: ~57.5 fps 3D, 55.3 with the earlier 0.5B brain talking (2026-12-23); ~58 fps 3D with the 1.5B release brain (2026-12-24, not talking).

## 2. Not measured — documented, not estimated

* Cold/warm start of the **real app** (only the debug Bunny lab was started), battery drain in mA, CPU % over time.
* Frame drops on Mochi's real screen (the vault would need unlocking; the lab draws the same 3D view).
* Background/foreground and repeated open/close cycles, low-memory and low-storage conditions, process recreation on the phone.
* Background instrumentation timing: this vivo freezes instrumentation that runs without a foreground activity; `MochiAuditDeviceTest` stalled at model load (it reported classifier and stamp numbers, then stopped). The foreground lab runs above replace it.
* Phones with 4, 6 and 12 GB: not available.

Commands for these are in RELEASE_READINESS.md.

## 3. Static review of resource handling

| Area | Finding |
|---|---|
| Model unloading | `PetModelHost` unloads 60 s after the last screen closes, at once on `TRIM_MEMORY_RUNNING_LOW/CRITICAL/≥MODERATE` and `onLowMemory`. Good. |
| Unnecessary reloads | None found: `open()` cancels a pending unload; the stamp avoids re-hashing. |
| UI-thread blocking | Model load, hashing, classifier load and vault reads run on the `pet-brain` worker / `Dispatchers.IO` / `pet-talk` thread. `PetScreen.speak` awaits them in coroutines. No blocking found. |
| Race: newer event vs. reply | `PetTalk.next()` marks newest then cancels; `PetSpeaker` resumes then checks — covered by existing tests. |
| Possible hang (low) | `PetModelHost.unloadNow()` waits `while (writing > 0) lock.wait(5_000)` with no upper bound; a native reply that never returns would block the worker (and every later load) forever. `PetSpeaker.modelStalled` stops new replies but not this wait. `pet/PetModelHost.kt:114` |
| Message flooding | Chat analysis reads at most 80 messages and only the last hour; one analysis per event + every 30 s. Fine. |
| Storage | Voice build: ~1 GB APK (GGUF stored uncompressed) + 940 MB unpacked copy. The copy is orphaned when a later build has no pin (INT-3). Pin-only follow-up builds avoid the APK copy (64 MB APK). |

## 4. Suitability by phone RAM (from code + measurements)

| RAM | Voice model | Classifier, rules, animation |
|---|---|---|
| 4 GB | **Never loads** (`PetModelHost.ENOUGH_RAM` = 5.3 GB); built-in lines only. Download is not offered. | yes |
| 6 GB (~5.5 GB reported) | Loads only if `availMem` > model + 300 MB at that moment; often not with other apps open (estimate). | yes |
| 8 GB | Loads; replies at the edge of the 7 s budget on a Snapdragon 695 (measured). | yes |
| 12 GB | Loads; speed depends on CPU, not RAM (not measured). | yes |
