# Improvement roadmap

Ordered by how much each change protects the couple's experience per unit of risk. Issue IDs refer to FAILURE_CASES.json. Items marked **approval** change emotional behaviour, model configuration or training data, and were not done.

## Done in this audit (uncommitted, tested)

| ID | Change | Files |
|---|---|---|
| VOICE-1 | Live words check the opening against her last 10 lines (≥12 chars) before showing anything | `pet/PetSpeaker.kt`, `pet/PetLines.kt` |
| TONE-2 | Negation after the word in Tamil script and Tanglish (one particle allowed) | `together/Insights.kt` |
| VOICE-2 | Hedged hunger/sleep claims checked ("I'm a bit hungry"); "Feed me together?" kept as designed | `pet/PetRules.kt` |
| VOICE-3 | Lively built-in lines wait while the chat is tense or low | `pet/PetSpeaker.kt` |
| PET-SOS-1 | During the SOS calm only SOS events get words | `pet/PetTalk.kt`, `ui/PetScreen.kt` |
| tooling | Bunny lab `--ez live true`; audit harnesses (env-gated); regression tests; device test | `app/src/debug/...`, `app/src/test/.../Mochi*.kt`, `app/src/androidTest/.../MochiAuditDeviceTest.kt` |

## Next (weeks 1–2): wiring that is already designed and trained for

1. **INT-6 — log every shared care event into memory** (`PetKeeper.log` from the Messenger pet flow, event time). Fixes 6/20 couples with no partner memory. Low risk. Test: MochiPersonalitySim memory vs full-information agreement → 20/20.
2. **INT-1 — raise the time and need cues**: GOOD_MORNING / GOODNIGHT on the first open in the morning / at night, HUNGRY / SLEEPY when crossing thresholds while the screen is open, MESSAGE_RECEIVED and PARTNER_CAME_ONLINE while the screen is open. These are trained and have rules; only triggers are missing.
3. **INT-5 — "Teach Mochi a word"** next to Nicknames (validation and wipe already exist).
4. **MEM-1 — grounding**: the activity next to "yesterday" must match `memory.yesterday`; add "usually/normally". Low risk; mirror the change in the training notebook's checker.
5. **INT-3 — clean up `mochi-v23.gguf`** when a build has no pin; **INT-2** — expose which voice is loaded (pin prefix) in debug builds.
6. **INT-4 — show the line's mood on her face** for the length of the line, unless the reaction is quiet.
7. **PERF-3** — bound `PetModelHost.unloadNow`'s wait.

## Decisions for you (approval)

8. **TONE-1 — stop treating stress as a fight.** Measured option: only anger words count toward "tense" (false tension 37→12 on the evaluation set, +7 missed). Stronger option: require anger addressed to the partner ("you", "nee", "un mela"). Either way, keep "low" for one-sided stress so the pet is supportive.
9. **TONE-5 — rewrite the chat_tense built-in lines** so a wrong guess is harmless ("I'm here with you both" instead of "I don't like grumpy faces"; drop "hiding till the frowns go away"). This edits `pet_prompt.json`.
10. **PRIV-1 — chat awareness opt-in**, asked once, and shown to both partners.
11. **Emote safety** — restrict the grammar's emote list per call like mood/anim (no 🎉🏆🔥 while the chat is tense or low). V2.3 already avoids them (0/89); the previous model did not (10/89).

## Model work (approval; retraining)

12. **TONE-3 — tension model.** The classifier is strong overall (macro-F1 0.62 alone) but can't reach the tension threshold. Collect more varied *fictional* conflict data (indirect, sarcastic, calm-but-serious), add "addressee" examples (angry at the referee vs at you), calibrate with temperature scaling on a held-out family split, then choose thresholds from the calibrated curve. Keep "rules first" for loving/cheerful where precision is 1.0.
13. **Classifier window (TONE-4)**: score the last four *emotional* turns, not the last four turns, so "btw did you eat?" doesn't wash out a fight.
14. **Voice V2.4 data**: more varied tense-register lines (V2.3 repeats "A soft X. I can sit with you."), a few hundred examples per new cue from step 2, and negative examples for invented "yesterday X" claims.

## Performance (measure first on Mochi's real screen)

15. **PERF-1**: while the voice writes, cap 3D at 30 fps or write with one thread when the 3D view is animating; compare fps and words-latency on the vivo.
16. **PERF-2**: warm the system-prompt cache when Mochi's screen opens (the first reply after load is the one that times out); consider a smaller voice for phones that load it but are slow.
17. Repeat the device runs on a 6 GB and a 12 GB phone and in the release build (`-PreleaseTest=true`).

## Longer term

18. Per-couple temperament chosen at adoption (needs training data).
19. "Less like this" (fills `disliked`; plumbing exists, INT-7).
20. A native-speaker review of the Tamil-script word lists and evaluation conversations.
