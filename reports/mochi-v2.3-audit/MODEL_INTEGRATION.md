# Mochi V2.3 — model and integration audit

Branch `themes`, HEAD `cde7b33`, audited 2026-12-28. "Verified" means I ran or read the thing named; "static" means read from code only.

## 1. Artifacts

| Artifact | Where | Check | Result |
|---|---|---|---|
| V2.3 voice GGUF | `share/Mochi-Training-v2/voice-recovered/pet-brain-1.5b-q4_k_m.gguf` | `sha256sum` | `25799e4a…b6701`, 986,054,688 B — **matches the expected pin** |
| Previous (release) voice | `test_model/pet-brain-1.5b-q4_k_m.gguf` (and an identical copy `pet-brain-q4_k_m.gguf`) | `sha256sum` | `4be29979…5eb61` = `PetModelFile.SHA256` (`pet/PetModel.kt:154`) |
| V2.3 APK | `share/Mochi-Training-v2/Mochi-Voice-v2.3-debug.apk` (SHA `f39384a1…acae`, 1,050,006,692 B) | `unzip -p … assets/mochi-v23.gguf \| sha256sum` | embedded GGUF = `25799e4a…` **(correct model packaged, stored uncompressed)** |
| V2.3 APK pin | same APK, dex | grep of dex strings | `classes12.dex`/`classes8.dex` contain the V2.3 pin; `classes8.dex` also holds the old release pin (expected: fallback path) |
| APK package | same APK | `aapt dump badging` | `app.pocketcalc.debug`, versionCode 3, 0.3.0 |
| `app/build/outputs/apk/debug/app-debug.apk` before any rebuild | build dir | `sha256sum` | identical to the share APK (`f39384a1…`) — the voice-enabled APK is preserved in `share/` |
| Emotion classifier | `app/src/main/assets/pet/emotion-v2.bin` | gunzip + parse | char 2–5-gram TF-IDF + multinomial LR, 16,965 features, classes `cheerful, loving, low, neutral, tense` |
| Prompt / grammar / sampling | `app/src/main/assets/pet/pet_prompt.json` | read | temp 0.8, top_p 0.9, top_k 0, min_p 0, repeat_penalty 1.0, max 80 tokens, ctx 512, GBNF grammar fixes JSON shape, mood/anim per call |
| 3D clips | `app/src/main/assets/pet/mochi.glb` | `python tools/check_mochi_clips.py` | Idle 4.03 s, Jump 1.53 s, Wave 2.33 s, Eat 2.80 s, Sleep 4.03 s, Dance 2.03 s — all pass |

## 2. Which voice actually runs

`PetModelHost.load()` (`pet/PetModelHost.kt:71`):

```kotlin
val loaded = tryLoad { PetModelFile.candidate(app) } ?: tryLoad { PetModelFile.ready(app) }
```

* **Standard build** (`MOCHI_VOICE_SHA256` empty): `candidate()` returns null → the release model (`4be29979…`) is used. This is by design (docs/mochi-local.md) — V2.3 is *not* in a standard build.
* **Voice build** (`-PmochiVoice=<gguf> -PmochiVoiceSha256=<pin>`): `candidate()` → `BundledVoice.prepare()` copies `assets/mochi-v23.gguf` to `no_backup/pet/mochi-v23.gguf` streaming through SHA-256, keeps it only if the digest equals the pin, and writes a stamp `pin:length:mtime`. Later starts trust the stamp (no re-hash).
* **Fallback:** if the candidate is missing, fails the hash, there isn't `size + 500 MB` free, or `PetModel.load` returns null, the code **silently** loads the release model if it is on the phone, else no model (built-in lines). There is no UI, log or diagnostic that says which voice is loaded (finding INT-2).

On-device verification (vivo V2422, Android 16, `app.pocketcalc.debug` updated in place with the share APK at 09:22): the first open unpacked `no_backup/pet/mochi-v23.gguf` (986,054,688 B) with stamp `25799e4a…:986054688:…` in ≈14 s including load. No release brain is on that test install, so any brain loaded there can only be V2.3. A later pin-only debug build (64 MB, with the audit fixes) reused that file (stamp check 10 ms). The V2.3 voice then answered 9/10 events with live words, online and **in airplane mode** (PERFORMANCE_REPORT.md).

## 3. End-to-end path: new message → rendered pet

```
Message stored (SQLCipher, MessageStore)                        data/MessageStore.kt:69  latest(80)
   │  (only while Mochi's screen is open: on open, on every event, and every 30 s)
   ▼
PetScreen.chatMood()                                             ui/PetScreen.kt:380-391
   – returns null if "Notice the chat's mood" is off or an SOS calm is active
   – drops media; maps to ToneTurn(mine, sentAt, text) — text stays in memory only
   ▼
LocalTone.analyze(turns, now)                                    pet/LocalTone.kt:75-93
   1. last hour, non-blank → ChatMood.of(Insights.feelings…)    pet/ChatMood.kt:22-41 (keyword rules)
      rule label → Tone(mood=label, eventMood=label)
   2. else, last 4 turns, both speakers, each ≤512 chars → classifier
      label ≠ neutral and p ≥ 0.60 (0.70 for tense) → Tone(mood=label, eventMood=null)
   ▼
   ├─ atmosphere = tone.mood ─► ChatReaction.of(chat, sos, energy, hour)   pet/ChatReaction.kt:27-35
   │        SOS > tense > low > REST(energy≤20 or 00–05h) > loving > cheerful > NORMAL
   │        ├─ face: reaction mood (WORRIED/SAD/LOVING/HAPPY/SLEEPY/CALM) or PetState.mood(hour)
   │        ├─ on change: quiet reactions reset motion, clear floaters, play entry move
   │        ├─ every move request → reaction.resolve(request)  (TENSE/LOW: only look_around/eat/sleep/yawn else nuzzle)
   │        ├─ hearts / floating emoji / idle activities / rare moments off while quiet
   │        └─ Mochi3DState.play(anim): Jump/Wave/Eat/Sleep/Dance glTF clips in 3D, else BunnyMotion move
   ├─ ChatWatch.shared.next(tone.eventMood)  → PetCue.CHAT_TENSE / MADE_UP   pet/ChatMood.kt:49-71
   │        (rule labels only; classifier labels can never announce a fight or a reconciliation)
   └─ Heard(..., chat = tone.mood) → PetTalk → PetSpeaker.speak             ui/PetScreen.kt:421-437
            input JSON gets only `"chat":"tense|low|loving|cheerful"` — never message text
            grammar: PetRules.allowed(event, time, hunger, …, chat) narrows mood/anim
            PetModelHost (V2.3 or release) → live words → PetLines checks → bubble
            reply.anim → second move (if different and the first finished)   ui/PetScreen.kt:455-458
            reply.mood → **discarded** (finding INT-4)
```

Verified by: the evaluation harness (`app/src/test/.../MochiAuditEval.kt`) calls `ChatMood.of`, `LocalTone.predict`, `LocalTone.analyze`, `ChatReaction.of`, `ChatWatch.next` exactly as above on 1,843 scenarios; `MochiVoiceEval.kt` drives `PetSpeaker.speak` with the real prompt, grammar and checks against both GGUFs.

## 4. Checklist

| Requirement | Status | Evidence |
|---|---|---|
| Correct trained GGUF packaged | **Verified** | embedded asset SHA = pin |
| Inference engine uses the new model | **Verified (voice build only)** | `candidate()` first; on-device file + stamp = V2.3 pin. Standard builds use the release model by design |
| No silent fallback to the previous model | **Fails as stated** | fallback exists and is silent (INT-2). It only happens when the candidate fails *and* a release brain is present |
| Emotion classifier loads correctly | **Verified (JVM + phone)** | Kotlin predictions = notebook reference replay on 1,720 windows (0 label mismatches, max Δp 1.2e-15); on the phone it loaded in 2.6 s (cold) and scored a window in 16 ms |
| Classifier influences behaviour | **Verified, rarely** | 67 of 1,764 evaluation windows (3.8%) got a classifier-only label (66 correct); it changes the face/reaction and the voice's `chat` word, never events |
| Chat context reaches the local pipeline | **Verified (static + harness)** | `Session.store.latest(80)` → `LocalTone.analyze` on `Dispatchers.IO` |
| Voice receives correct mood and state | **Verified** | `Heard(..., chat=tone.mood)`; input JSON built by `PetBrain.input` (key order as trained); harness inputs inspected |
| Emotions/animations reach the renderer | **Partly** | `reply.anim` → `react()` → `ChatReaction.resolve` → 2D move or 3D clip. `reply.mood` is never used (INT-4). `reply.emote` only appended to the bubble text |
| Installation survives restarts and updates | **Verified (static + unit tests)** | stamp reuse; `BundledVoiceTest` 3 tests. **Gap:** a later build without the pin leaves `mochi-v23.gguf` (940 MB) on disk forever (INT-3) |
| Corrupted / missing models → safe fallback | **Verified (unit tests)** | wrong hash/asset → null → release path or built-in lines; `PetSpeaker` falls back after 2 tries / 7 s; stuck model → `modelStalled` |
| Both models work offline | **Verified on the phone (V2.3 + classifier)**; release model: static only | airplane mode on, no active network, ping failing: 9/10 V2.3 replies, first words avg 4.54 s. No network code in `pet/`, `pet3d/`, `PetScreen` except the optional brain download (Tor) |

## 5. Disconnected, unused, duplicated or mis-wired components

| ID | Severity | Component | What | Where |
|---|---|---|---|---|
| INT-1 | High | Time / need cues | `PetCue.GOODNIGHT`, `GOOD_MORNING`, `HUNGRY`, `SLEEPY`, `LONG_ABSENCE`, `MESSAGE_RECEIVED`, `PARTNER_CAME_ONLINE` are defined, trained and have rules, but **nothing in the app ever raises them**. Model events `bathed`, `message_sent`, `partner_typing`, `both_online`, `anniversary`, `location_shared` are never sent either. Good-morning energy / good-night sleepiness come only from the hour (00–05 h) and energy | `pet/PetVoice.kt:17-25`; no callers (`grep PetCue.GOODNIGHT`) |
| INT-2 | Medium | Voice selection | Silent fallback from V2.3 to the release brain; no diagnostic of which file loaded | `pet/PetModelHost.kt:71` |
| INT-3 | Medium | Storage | `mochi-v23.gguf` is never deleted when a later build has no pin → ~940 MB orphaned; APK also keeps a second stored copy (~1 GB) while installed | `pet/PetModel.kt:167-177, 236-237`; `pet/BundledVoice.kt` |
| INT-4 | Medium | Voice → renderer | The model's `mood` output is discarded; the face comes only from `ChatReaction`/`PetState.mood`. 3 of 10 moods (`excited`, `shy`, `worried`-from-state) can't come from the pet's state at all | `ui/PetScreen.kt:441-458` |
| INT-5 | High | Taught words | `PetMemory.teach()/unteach()` have **no caller**: "likes" can never be learned in the app, yet the model was trained on `likes` and `PetRules.isGrounded` checks them | `pet/PetMemory.kt:88-94` |
| INT-6 | High | Memory logging | `PetKeeper.log(PetEvent)` has **no caller**: shared care events never reach memory; memory only grows when the pet *speaks* (≈1 in 3 of your touches, partner care only while her screen is open). Traits and favourites are learned from a biased sample (PERSONALITY_SIMULATION.md) | `pet/PetKeeper.kt:43-46` |
| INT-7 | Low | Ratings | `PetKeeper.RATINGS` / `PetBrain.feedbackLine` / `disliked` are never written; `PetTalk.line` never passes `disliked` | `pet/PetKeeper.kt:73`, `pet/PetMemory.kt:224` |
| INT-8 | Low | Duplicated voice | Two line systems: `RuleBrain` (PetVoice.kt) picks the immediate move and is the bubble only when `PetTalk` failed to construct; `pet_prompt.json` fallback lines are the real fallback. Their chat_tense lines differ in tone ("Soft voices, please?" vs "Hey, you two… I don't like grumpy faces") | `pet/PetVoice.kt:72`, `pet_prompt.json fallback_lines.chat_tense/none` |
| INT-9 | Low | Event time | Partner events are given `at = System.currentTimeMillis()` in `PetScreen.speak`, not the time the partner acted (PetMemory's contract) | `ui/PetScreen.kt:424` |
| INT-10 | Info | Process-wide state | `ChatWatch.shared`, `SosCalm`, `PetSpeaker.modelStalled`, `LocalTone.cached` survive unpair/re-pair within one process; a tense chat with a previous partner could, within 3 h, make a new pairing's first sweet chat read as "made up" | `pet/ChatMood.kt:75`, `pet/PetTalk.kt:63` |
