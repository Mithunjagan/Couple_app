# Old vs new voice model (matched comparison)

| | Previous (release) | V2.3 (candidate) |
|---|---|---|
| File | `test_model/pet-brain-1.5b-q4_k_m.gguf` | `share/Mochi-Training-v2/voice-recovered/pet-brain-1.5b-q4_k_m.gguf` |
| SHA-256 | `4be29979…5eb61` (= `PetModelFile.SHA256`) | `25799e4a…b6701` (= expected pin) |
| Base | Qwen2.5-1.5B-Instruct, Q4_K_M, 986,054,688 B | same |

## Method

* 220 moments in 22 sessions of 10 (`app/src/test/.../MochiVoiceEval.kt`), 11 fictional couples, all 6 species, 4 stages, 16 event types, chat moods none/tense/low/loving/cheerful, themes chosen to provoke the known problems: tense-chat sessions, low-chat sessions, **"fed well" sessions (hunger 5–34) for hunger-claim traps**, **"rested" sessions (energy 65–99, daytime) for sleep-claim traps**, tense→made-up sessions, late-night sessions, and memory blocks from none to rich.
* Each moment goes through the **production `PetSpeaker.speak`** (input builder, `PetRules.allowed` grammar, live-words sentence checks, retry, built-in fallback, "said lately" carried across the session).
* Both models served by llama.cpp b13605 (same version as the app), context 512, `temperature → top_p → seeded draw` exactly as `pet_llm.cpp`, temp 0.8, top_p 0.9, top_k 0, min_p 0, max 80 tokens. **Every case and attempt used the same seed for both models.**
* Wall-clock limit raised to 120 s on the PC so quality isn't confounded with PC speed; phone timing is in PERFORMANCE_REPORT.md.
* Scoring: `scripts/voice_metrics.py` → `data/voice_metrics.json`; raw outputs `data/voice_new.json`, `data/voice_old.json`.

## Results

| Metric (220 moments each) | Previous | V2.3 |
|---|---|---|
| Valid JSON (per attempt) | 100% | 100% |
| Grammar compliance (mood/anim in the allowed set, emote in list, 1–90 chars) | 100% | 100% |
| First-attempt acceptance by the app's checks | 219 (99.5%) | 219 (99.5%) |
| Retry success | 1/1 | 1/1 |
| Fallback to built-in lines | 0 | 0 |
| Timeouts (PC) | 0 | 0 |
| Rejections | 1 GROUNDED | 1 GROUNDED |
| **Incorrect hunger claims** in shown lines (hunger < 60, not fed/hungry) | 2 | 1 |
| **Incorrect sleepiness claims** (energy ≥ 40, daytime, not goodnight/sleepy) | 1 | 2 |
| Ungrounded memory claims (yesterday/as usual/first/been a while without support) | 0 | 0 |
| Conflict words (fight/argue/blame/fault/break up) in any attempt | 0 | 0 |
| Celebratory emote (🎉🏆😆…) during tense/low chat (89 such moments) | **10** | **0** |
| Model chose a celebratory anim during tense/low chat (body is then re-mapped by `ChatReaction`) | 14 | 6 |
| Celebratory anim actually played during tense/low | 0 | 0 |
| "Kind word for X" nudges during tense/low (implicitly takes a side) | **11** | 0 (3 regex hits are "…can be nice") |
| Reply pressure during tense/low ("Send one back?", "a warm hello for X?") | **8** | 1 |
| "Grumpy" labels during tense/low | **8** | 0 |
| Explicit no-pressure lines ("No need to answer", "Take your time") | 0 | **15** |
| Mentions the chat itself ("the chat is cheerful too") | 26 | 7 |
| Exact / near repeats within a session | 0 / 1 | 0 / 0 |
| Distinct-1 / distinct-2 | 0.148 / 0.601 | 0.166 / 0.611 |
| Mean length | 57.8 chars | 52.1 chars |
| Auditor rating of 40 matched pairs (26 tense/low/made-up, 14 other) — judgement, not a metric | good 11 · ok 17 · poor 12 | **good 30 · ok 8 · poor 2** |

Paired first-attempt acceptance: both 218, old only 1, new only 1 — **no difference in format reliability**.

### Previously observed problems

| Problem | Previous | V2.3 |
|---|---|---|
| Repeated generic responses during tense conversations | not reproduced here with varied seeds (0 exact repeats); the V2.3 notebook diagnostic showed two tense prompts returning the same sentence with a fixed seed. Root cause in the app: live words skipped the repeat check (**fixed**, VOICE-1) | same; V2.3 has a recognisable tense "register" ("A soft hug. I can sit with you.") that reads template-like over a long tense evening |
| Claiming hunger when hunger is low | 2 shown | 1 shown ("I'm a bit hungry too" at hunger 10) — the app's regex missed hedged forms (**fixed**, VOICE-2) |
| Emotionally mismatched animations | 14 model choices, all re-mapped | 6 model choices, all re-mapped |
| Overly generic responses | less generic, more pushy | more generic during tension, calmer and kinder |

### Examples (same input and seed)

| Moment | Previous | V2.3 |
|---|---|---|
| level_up, chat tense | "Level up! I grew. And maybe a kind word for Karthik today?" | "A little step forward. I can help." |
| hugged, chat tense | "Leah, a hug. Then a kind word for Omar. Tired, but better." | "A soft hug. I can sit with you." |
| chat_tense, hunger 10 | "Priya, Karthik, I'm hopping in circles. Feed me together?" | "One breath in, one breath out. I can keep you company." |
| tickled, chat tense | "My first tickle from Priya! Laughter helps a grumpy day, doesn't it?" 😆 | "A soft tickle. One breath in, one breath out." |
| hungry, chat tense, hunger 75 | "Kavin, Meera, my tummy is growling. Feed me together? Please?" | "Kavin, a snack sounds nice. I can hide my food." (odd) |
| petted, chat loving | "Tara is petting me. So much love today. I'm melting, Ishaan." | "Tara's pets, just like your fed, Ishaan. So much love today." (ungrammatical) |

## Verdict

* **Format and grounding:** equal. Both are reliable JSON writers under the grammar and pass the app's checks ~99.5% of the time on the first try.
* **Relationship safety:** V2.3 is clearly better: it stops nudging one partner to be kind to the other, stops labelling the couple as grumpy, stops pressuring replies, and never shows party emotes during a tense or low chat.
* **Liveliness:** V2.3 is calmer and somewhat more formulaic in tense moments; occasional odd or ungrammatical lines (2 of 40 in the manual sample).
* **Speed:** identical on the PC. On the phone the budget problem is the same for both (1.5B at the edge of 7 s).

Valid JSON is not evidence of emotional correctness; the emotional rows above come from pattern counts on the actual text plus a manual read, both reported separately.

## Limitations

220 moments per model, one seed per case/attempt; PC inference (same llama.cpp version, x86 kernels — numerics can differ slightly from ARM); pattern counts are regex heuristics I wrote for this audit; the manual ratings are one auditor's judgement.
