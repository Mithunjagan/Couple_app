# Privacy and offline audit — Mochi pet subsystem

Scope: everything that reads chat content for the pet (`ui/PetScreen.kt`, `pet/LocalTone.kt`, `pet/ChatMood.kt`, `together/Insights.kt`), everything that runs the pet's models (`pet/PetModel*.kt`, `pet/BundledVoice.kt`, `cpp/pet_llm.cpp`), and what the pet stores (`pet/PetKeeper.kt`, `pet/PetMemory.kt`). Static reading plus device logcat from the test phone. No real messages were read: device checks used `app.pocketcalc.debug`, whose chats are synthetic; the real app `app.pocketcalc` was not opened, inspected or modified (its `lastUpdateTime` stayed `2026-12-27 11:37:07`).

## Verdict

**Raw conversation content is analysed only on the device, in memory, and never leaves it for pet analysis.** I found no network path, log, file, preference or prompt that carries message text out of the analysis step. The concerns below are about consent, defaults and storage hygiene, not about leaks.

## Data flow of chat content

| Step | What holds message text | Where | Lifetime |
|---|---|---|---|
| `Session.store(context).latest(80)` | decrypted rows from SQLCipher | heap | one call (`ui/PetScreen.kt:384`) |
| `ToneTurn(mine, at, text)` | text | heap, `Dispatchers.IO` | one `analyze` call (`pet/LocalTone.kt:12` comment: "Never put turns into PetMemory, telemetry or a model prompt") |
| `Insights.feelings(text)` | tokens | heap | one call |
| `LocalTone.predict(window)` | 4 turns joined with `a:`/`b:` tags | heap | one call |
| Output | **one word**: `tense` / `low` / `loving` / `cheerful` or nothing | `atmosphere` (Compose state), `Heard.chat` → model input `"chat":"…"` | while the screen is open |

* **Vanishing (disappearing) messages are never analysed**: they live only in `chat/VanishRoom` RAM and are not in `MessageStore`.
* Media messages are dropped (`filterNot { it.media }`).
* Analysis runs **only while Mochi's screen is open** (on open, on each pet event, and every 30 s), never in the background.
* Strings are JVM-immutable, so text cannot be zeroed after use; it becomes garbage at the end of each call (same as the chat screen itself).

## Checklist

| Area | Finding | Evidence |
|---|---|---|
| Network calls from the pet subsystem | **None for analysis or inference.** The only network use is the optional brain download (`BrainDownload.fetch` → `TorTransport.get`, through Tor, redirects allowed only to `github.com` / `*.githubusercontent.com`, `PetModelDownload.kt:124`). It sends no chat or pet data. | `grep` for URL/HTTP/Socket in `pet/`, `pet3d/`, `PetScreen.kt`, `Mochi3D*.kt` |
| Third-party APIs | llama.cpp (native, in-process), Filament (rendering), org.json. No AI service, no cloud API. | `app/build.gradle.kts`, `cpp/` |
| Analytics SDKs | **None** (no Firebase, Crashlytics, Sentry, AppCenter, Mixpanel, Amplitude, Bugsnag). | grep of build files and sources |
| Crash reporting | None. Native `llama_log_set`/`ggml_log_set` set to a no-op (`cpp/pet_llm.cpp:120-121`). | static |
| Logcat | Pet code logs only `Mochi3D` lifecycle lines (debug); release builds strip `android.util.Log` via R8 `-assumenosideeffects` (`app/proguard-rules.pro:14-20`). **Device check:** every line from the debug app's process during the on-device voice test (pid 6752) was vendor noise, Filament material warnings, `Mochi3D started/freed`, and `MochiVoice` timing lines (numbers + source). No prompts, names, replies or message text. | `data/device/voice_no_live_online.txt` (filtered) |
| Temporary files | `no_backup/pet/mochi-v23.gguf.part`, `pet-brain-q4_k_m.gguf.part`: model bytes only, deleted on failure. | `BundledVoice.kt`, `PetModel.kt` |
| SharedPreferences | The pet uses none. Its settings (3D, chat awareness, nicknames, memory) are rows in the vault's encrypted `meta` table (`data/Session.kt:109-113`). | grep |
| Local model storage | `noBackupFilesDir/pet/` (app-private, excluded from backup). Contains model weights and stamps only. | `PetModel.kt:248` |
| Database storage | Pet memory = JSON of event types, who, when, taught words (none can be taught today: INT-5), nicknames — in SQLCipher `meta`. **No chat text, no chat moods**: `chat_tense`/`made_up` are never logged (`PetMemory.kt:52`). | static + `PetKeeperTest` |
| Backups | `allowBackup=false`, `fullBackupContent=false`, `data_extraction_rules.xml` excludes every domain for cloud and device transfer. | `AndroidManifest.xml:35-37` |
| Memory retention | Analysis inputs: one call. `ChatWatch.shared` keeps the last mood word and the time of the last tension (no text) for the process lifetime. Model prompt/user bytes are wiped (`pet_llm.cpp:196-197, 275-278`) and the KV cache is trimmed back to the system prompt after every reply (`:273-274`). | static |
| Model prompts | Contain pet name, species/stage, care stats, time slot, streak, who is online, nicknames, event, last 3 event types, memory block, and the **one chat word**. Never message text. | `PetBrain.input` (`PetMemory.kt:186-201`); harness inputs inspected |
| Debug information | `Bunny lab` (debug builds only) logs timings and sources, never words. | `app/src/debug/.../LabVoice.kt:68` |
| Chat awareness disabled | **Verified**: `chatMood()` returns null when off (`PetScreen.kt:381`); 60 replayed strong-signal scenarios with awareness off → 0 chat reactions, 0 spoken cues, 0 non-neutral moods (EMOTION_EVALUATION.md). Toggling off also clears `atmosphere` (`PetScreen.kt:997`). | harness + static |
| SOS | Chat analysis is skipped during the 30-min SOS calm; SOS lines never reach the model or the memory (`PetSpeakerTest.sosNeverReachesTheModelOrTheMemory`). | tests |
| Airplane mode | **Verified on the phone**: airplane mode on, `Active default network: none`, ping to 1.1.1.1 failing before and during; the V2.3 voice answered 9/10 events (first words 3.7–6.0 s). Restored afterwards. | `data/device/voice_live_airplane.txt` |

## Traffic classes (for the record)

| Traffic | Contains | Path |
|---|---|---|
| Normal messaging | end-to-end encrypted envelopes | Tor onion service (unchanged by the pet) |
| Pet care events (feed/play/hug/pet/adopt/rename, hidden notes) | encrypted shared items | same messaging path — this is the shared pet, not analysis |
| Optional brain download | GET of a public GGUF | Tor → GitHub release asset |
| Pet chat analysis and inference | — | **none (on device)** |

## Concerns and recommendations

| ID | Severity | Concern | Recommendation |
|---|---|---|---|
| PRIV-1 | Medium | **Chat awareness is ON by default** (`PetKeeper.noticesChat` returns true unless set to "0", `pet/PetKeeper.kt:58`). The feature reads *both partners'* messages; the partner cannot turn it off on the other phone. Everything stays local, but this is an implied-consent default for inferring someone's mood. | Ask once on first visit to Mochi's screen (off until chosen), and show both partners whether the other has it on (a shared, content-free flag), as the Insights feature already does for its summaries. |
| PRIV-2 | Low | The menu item "Stop noticing the chat's mood" is the only disclosure of what is read. | One sentence in the menu or a help sheet: "Mochi reads the last hour of both sides' messages on this phone to pick one mood word. Nothing leaves the phone." |
| PRIV-3 | Low | Model files (~1.9 GB with a voice build: APK copy + unpacked copy) and the orphaned `mochi-v23.gguf` (INT-3) are not personal data but are storage the user can't see or remove. | Clean up the candidate when the pin is gone; show model storage in Settings. |
| PRIV-4 | Info | Debug builds keep `Log.i` lines (timings only); release strips them. Debug-only `-PallowScreenshots=true` must never be used for a shipped build. | — |

No issue in this audit requires sending data anywhere; none of the fixes touch encryption or messaging.
