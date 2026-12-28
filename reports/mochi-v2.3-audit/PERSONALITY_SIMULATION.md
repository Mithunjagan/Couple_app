# Personality and memory — 20 couples × 30 days

Harness: `app/src/test/kotlin/app/pocketcalc/pet/MochiPersonalitySim.kt` (controlled clock from 2026-11-28, seeded). Outputs: `after/data/personality_sim.json` (memory, state and built-in lines per day) and `model_day30/data/personality_sim.json` (same, plus five V2.3-written lines per couple on day 30). All couples, pets and names are fictional.

## 1. What personalization actually exists

| Kind | What it is | Where | Reaches |
|---|---|---|---|
| Pet identity | name (adopt/rename), species, stage (from shared XP) | `PetLogic.state` replays shared events on both phones | model input, screen |
| Partners | "you"/"partner" per event; optional nicknames | `PetKeeper.names` in the vault | model input, built-in lines (`{P}`, `{Y}`) |
| Care state | hunger, happiness, energy, bond, streak | `PetLogic` | model input, mood, face, moves |
| **Local memory** | a log of event types (who, when) → once a day: up to 3 traits (`loves_hugs`, `foodies`, `playful`, `splashy`, `night_owls`, `early_birds`, `chatty`), each partner's favourite care, what happened yesterday, and whether this event is `first`/`usual`/`rare`; taught words (`likes`) | `PetMemory` JSON in the vault's `meta` table | model input as a small `memory` block |
| Chat mood | one word | computed live, never stored | model input, reaction |

* **Context-based personalization** = everything above is put in the prompt each time. The model's weights never change on the phone.
* **Model learning** = none on the device. There is no fine-tuning, no ratings loop (`RATINGS`/`disliked` are never written, INT-7), and the only "learning" is the daily habit summary.
* So the pets differ between couples by their name, species, nicknames, care state, and a ~4-field memory block. They do not develop a voice of their own.

## 2. How the simulation follows production

Each couple has a care profile (who cares, what kind, at what hours, how often, gaps, renames, a "Forget everything" on day 20 for two couples, an app restart on day 15 for all). Shared care events feed `PetLogic` exactly as on both phones. **This phone's memory only hears an event when `PetScreen` speaks for it**: about 1 in 3 of your own touches (`PetWhims.speaks`), every first and milestone, and the partner's care **only while Mochi's screen is open on this phone**. That is the production path, because `PetKeeper.log` has no caller (INT-6). For comparison, the harness also keeps a "full-information" memory that logs every shared care event, which is what the design intends.

## 3. Results

| Requirement | Result | Evidence |
|---|---|---|
| Remembers its name | **Yes**; renames apply on both phones and reach the model input (Appu → "Appu Kutty", Momo → "Momo Bear" on day 10) | `days[].name` |
| Recognises both partners | **Yes in input** (`event.by`); the model credited the right partner in 85/85 care lines (heuristic) in the voice run | VOICE run |
| Uses nicknames correctly | **Yes** when set; `{P}` → "your partner" when not. No nickname from one couple appeared in another's lines (0 leaks in 3,150 built-in + 100 model lines) | §4 |
| Remembers taught words | **Not reachable**: `PetMemory.teach()` has no caller in the app (INT-5). 0 likes in any memory block | static |
| Responds to individual care patterns | **Partly.** Traits match the full-information memory for **14/20** couples, and the partner's favourite care for **14/20**. **6/20 couples have zero partner events in memory** (partner cares while this phone's pet screen is closed), so the partner's favourite is missing or wrong and traits skew (e.g. Mochi misses `loves_hugs`; Sundal and Ginger learn no traits at all) | `memory` vs `memory_full` |
| Develops consistent traits | Trait set changes 0–6 times in 30 days (mean 2.6), because traits are recomputed daily over the last 14 active days with hard thresholds. Example: Mochi `early_birds` (day 6) → `+foodies, loves_hugs` (day 12–18) → `foodies, early_birds` (day 24) | `days[].memory` |
| Remembers preferences | Only through favourites/traits; no explicit preferences beyond taught words, which can't be taught | — |
| Avoids unnecessary repetition | Built-in lines: 2 repeats within the last-10 window out of 3,150 (0.06%). Model lines: 0 exact repeats in the voice run | §4 |
| Responds differently across couples | Built-in lines: mean pairwise overlap of couples' line sets 0.20 (Jaccard). Model day-30 lines: word overlap 0.21; 9 distinct final trait sets across 20 couples. Differences come from names, species words ("flippers", "bear hug", "quack") and memory, not from personality | §4 |
| Preserves memories across restarts | **Yes**: memory block identical before and after reloading from the vault text (18/18 couples that were active on day 15) | `restart_identical` |
| Respects deleted memories | **Yes**: after "Forget everything" the memory block is empty and likes are gone (2/2); learning restarts from that day | `forget_cleared` |
| Prevents leakage between profiles | **Yes** within the app's data model: memory, names and settings are per vault. Process-wide `ChatWatch.shared`/`SosCalm` can carry a *mood timestamp* (no content) across an unpair/re-pair within one process (INT-10) | static |
| Avoids inventing memories | **Mostly.** Day-30 model lines: **3 of 92 invented a memory** that passed the app's checks: "Yesterday's feed, today's hug" and "Yesterday's snack…" when yesterday was *play*, and "Usually you bring snacks" without `now:"usual"`. `PetRules.isGrounded` only checks that a `yesterday` key exists, not which activity, and doesn't know "usually" (MEM-1) | `model_day30` |
| Avoids claiming events that never happened | Same 3 cases; no other false events found. Partner-event attribution was correct | — |

## 4. Numbers

| Metric | Value |
|---|---|
| Couples / days | 20 / 30 (two couples skip every 3rd or 4th day) |
| Shared care events | 40–300 per couple |
| Events reaching this phone's memory | 30–282 per couple; **partner events: 0 for 6 couples** |
| Memory block size (fields, mean) | 4.1 |
| Built-in lines said | 3,150, of which 533 distinct |
| Day-30 V2.3 lines | 100: 89 first try, 3 retried, 8 built-in |
| Day-30 lines referring to memory ("yesterday", "as usual", "been a while"…) | 35 / 100 |
| Ungrounded memory claims in day-30 model lines | 3 / 92 model lines (3.3%) |

## 5. Opportunities for better local personalization (no cloud, no retraining needed for the first four)

1. **Wire `PetKeeper.log`** to every shared care event from both phones (Messenger `pet` flow), not to "whenever she speaks". This alone fixes the 6/20 couples with no partner memory. Dedupe is already in `PetMemory.log`.
2. **A "teach Mochi a word" action** (the model and checks already support `likes`).
3. **Stable traits**: hysteresis (a trait appears at ≥1.2× threshold and stays until <0.8×) to stop daily flip-flopping.
4. **Stricter grounding**: check that the activity named next to "yesterday" equals `memory.yesterday`; add "usually"/"normally" to the usual-check (MEM-1).
5. Couple-chosen temperament at adoption (shy / bold / silly), stored and sent as a trait — needs a small amount of new training data so the voice honours it.
6. Use the existing ratings plumbing: a long-press "less like this" that fills `disliked` (already respected by checks and built-in lines).
7. Milestone memories (first hug date, the day she reached Teen) as dated facts the voice may mention only on their anniversary.

## 6. Limitations

Behaviour profiles are synthetic and regular; real couples are burstier. Only five model-written moments per couple on day 30 (PC inference). "Responds differently" is measured lexically, not by human judgement.
