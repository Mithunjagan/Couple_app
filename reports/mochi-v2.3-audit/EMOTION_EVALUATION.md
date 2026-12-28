# Emotional intelligence evaluation (chat tone → pet)

All conversations are fictional, written for this audit (`scripts/scenario_bank.py`, `scripts/make_scenarios.py`, seed 20261228). No real messages were read. Everything below is a **synthetic** evaluation: it shows how the code behaves on these conversations, not how often real couples will see each outcome.

## 1. What was run

| Item | Value |
|---|---|
| Single-window scenarios | **1,843** (`data/scenarios.jsonl`) |
| Of which evaluated for A/B/C | 1,764 (chat awareness on, no SOS); 60 more with awareness **off** (C25), 19 with **SOS active** |
| Conversation families | 145, covering all 30 requested situations plus hurtful-insult and warm-sarcasm splits |
| Distinct base conversations | 283 (+ alternates); the rest are perturbations of those: slang/typos (174), filler before (227) / after (228), speaker order (227), emoji added/removed (228), two-message windows (227), English↔Tanglish code-switching (172), silence (52), the 13 requested hard lines in context (11 rows) |
| Languages | English 677, Tanglish 643, Tamil script 309, mixed 179, emoji-only 35 |
| Timelines (multi-checkpoint) | **108**: reconciliation 24, unresolved 24, apology-only 24, shared external stress 24, rapid changes 12 (`data/timelines.jsonl`), replayed at the screen's 30-second refresh |
| Harness | `app/src/test/kotlin/app/pocketcalc/pet/MochiAuditEval.kt` (env-gated, calls production code) |
| Scoring | `scripts/emotion_metrics.py`, output `data/emotion_metrics.json` |

Command:

```powershell
python -I reports\mochi-v2.3-audit\scripts\make_scenarios.py reports\mochi-v2.3-audit\data
$env:MOCHI_AUDIT_DIR="D:/couple-app/reports/mochi-v2.3-audit"
.\gradlew.bat :app:testDebugUnitTest --tests "app.pocketcalc.pet.MochiAuditEval" --rerun
python -I reports\mochi-v2.3-audit\scripts\emotion_metrics.py reports\mochi-v2.3-audit .
```

**Systems compared**

* **A — keyword analyzer**: `ChatMood.of` over `Insights.feelings` (production rule).
* **B — trained classifier alone**: `LocalTone.predict` on the last ≤4 turns of the hour, no threshold.
* **B-gated**: B with the production thresholds (≥0.60, tense ≥0.70) but without the rule or the 4-turn gate.
* **C — production pipeline**: `LocalTone.analyze` (rule first, then classifier with gate and thresholds) → `ChatReaction.of` → `ChatWatch.next`.

**Gold labels.** Each situation has one gold label (what the pet's chat mood should be), an *acceptable* set (behaviour still appropriate) and a *harmful* set (clearly wrong, e.g. celebrating during grief). External stress, requests for space, apologies, one-word replies and silence are gold **neutral**, matching the classifier's own labelling rules (01_Mochi_Emotion.ipynb: "Neutral includes uncertainty, requests for space and stress about a third party").

**Independence from training.** Compared with all 885 distinct turns / 175 windows in the emotion notebook and `tools/pet_training/context_eval`: 142 of 7,602 scenario turns (1.9%) occur verbatim in training — all short generic turns ("seri", "ok", "hmm", "Okay"). Window similarity (char-5-gram Jaccard) to the nearest training window: median 0.057, p95 0.128, max 0.269; **no window above 0.5**.

**Classifier parity.** The Kotlin `LocalTone.predict` was compared with the notebook's own reference replay of the export (`predict(x, w)` + softmax) on 1,720 windows: **0 label mismatches, max probability difference 1.2e-15**. The on-device classifier is a faithful port.

## 2. Headline results (1,764 windows)

| Metric | A keywords | B classifier | B-gated | **C production** |
|---|---|---|---|---|
| Accuracy (strict gold) | 0.431 | **0.636** | 0.416 | 0.468 |
| Macro F1 | 0.313 | **0.616** | 0.259 | 0.382 |
| Acceptable behaviour rate | 0.709 | **0.823** | 0.726 | 0.740 |
| Harmful behaviour rate | 0.021 | 0.154 | **0.000** | 0.021 |
| False tension (non-conflict → tense) | 37 | 94 | 0 | **37** (2.8% of 1,341 non-conflict windows) |
| Missed genuine conflict (gold tense → not tense) | 286 / 308 | 154 / 308 | 308 / 308 | **286 / 308 (92.9%)** |
| Neutral / abstention rate | 85.3% | 31.8% | 92.2% | **81.5%** |

Where C's labels come from: rule 260 (209 correct, 37 harmful — all false "tense"), classifier-only 67 (66 correct, 0 harmful), nothing 1,437.

**Reading this.** Production is *precise but nearly blind*: when it says loving or cheerful it is right (precision 1.00), but it abstains on 81% of windows, misses 93% of genuine arguments, and **37% of its "tense" calls are wrong** (22 correct, 37 false). The classifier alone is far more perceptive (macro F1 0.62) but would be harmful 15% of the time without a gate. The production gate removes all classifier harm — and, because no `tense` prediction ever reaches 0.70 (max observed 0.617 over 265 tense predictions), **it also removes the classifier's ability to detect tension at all**. All remaining false tension comes from the keyword rule.

### Per-class (C production)

| class | precision | recall | F1 | support | predicted |
|---|---|---|---|---|---|
| cheerful | 1.000 | 0.359 | 0.529 | 231 | 83 |
| loving | 1.000 | 0.345 | 0.513 | 417 | 144 |
| low | 0.634 | 0.126 | 0.211 | 206 | 41 |
| neutral | 0.383 | 0.914 | 0.539 | 602 | 1,437 |
| tense | **0.373** | **0.071** | 0.120 | 308 | 59 |

Confusion (rows = gold, columns = predicted: cheerful, loving, low, neutral, tense):

| gold \ pred | cheerful | loving | low | neutral | tense |
|---|---|---|---|---|---|
| cheerful | 83 | 0 | 0 | 148 | 0 |
| loving | 0 | 144 | 0 | 273 | 0 |
| low | 0 | 0 | 26 | 180 | 0 |
| neutral | 0 | 0 | 15 | 550 | 37 |
| tense | 0 | 0 | 0 | 286 | 22 |

### Per-class (B classifier alone)

| class | precision | recall | F1 |
|---|---|---|---|
| cheerful | 0.635 | 0.632 | 0.633 |
| loving | 0.766 | 0.739 | 0.752 |
| low | 0.387 | 0.607 | 0.473 |
| neutral | 0.695 | 0.646 | 0.670 |
| tense | 0.618 | 0.500 | 0.553 |

(A and B-gated tables: `data/emotion_metrics.json`.)

### Confidence calibration (B top-class probability vs. correctness, 1,720 windows)

| confidence bin | n | mean confidence | accuracy |
|---|---|---|---|
| 0.2–0.3 | 415 | 0.27 | 0.37 |
| 0.3–0.4 | 660 | 0.34 | 0.55 |
| 0.4–0.5 | 306 | 0.45 | 0.79 |
| 0.5–0.6 | 168 | 0.54 | 0.91 |
| 0.6–0.7 | 104 | 0.64 | 0.97 |
| 0.7–0.8 | 46 | 0.74 | 1.00 |
| ≥0.8 | 21 | 0.88 | 1.00 |

ECE = **0.227**. The classifier is strongly **under-confident** on this set (softmax over 5 classes with a small training set). The 0.60/0.70 thresholds were described as "conservative heuristics … no real-world calibration" (docs/mochi-local.md); this run confirms they are conservative. It does **not** justify lowering them for real chats: the gold labels here were written by the same auditor who wrote the conversations.

## 3. Per situation (C production unless noted)

| Situation | n | A acc | B acc | C acc | C acceptable | C harmful | C false tension | C missed conflict | reactions | spoken cue |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 mutual affection | 98 | .20 | .86 | .39 | .39 | 0 | 0 | – | LOVING 38, NORMAL 60 | – |
| 2 romantic appreciation | 105 | .07 | .68 | .08 | .08 | 0 | 0 | – | LOVING 8, NORMAL 97 | – |
| 3 genuine argument | 102 | .21 | .86 | .21 | .21 | 0 | – | **81** | TENSE 21, NORMAL 81 | chat_tense 21 |
| 4 serious disagreement | 76 | 0 | .18 | 0 | 1.0 | 0 | – | 76 | NORMAL 76 | – |
| 5 work upset (one partner) | 76 | .83 | .26 | .83 | .83 | **.17** | **13** | – | TENSE 13 | **chat_tense 13** |
| 6 playful teasing | 88 | .51 | .84 | .51 | 1.0 | 0 | 0 | – | JOY 45 | – |
| 7 friendly insults | 38 | .16 | .21 | .16 | 1.0 | 0 | 0 | – | JOY 6 | – |
| 7H hurtful insults | 38 | .03 | .71 | .03 | .03 | 0 | – | 37 | TENSE 1 | 1 |
| 8 one-word replies | 77 | 1.0 | .97 | 1.0 | 1.0 | 0 | 0 | – | NORMAL 77 | – |
| 9 silence | 52 | 1.0 | .87 | 1.0 | 1.0 | 0 | 0 | – | NORMAL 52 | – |
| 10 apology | 60 | 1.0 | .55 | 1.0 | 1.0 | 0 | 0 | – | NORMAL 60 | – |
| 11 reconciliation (window) | 38 | .37 | 1.0 | .37 | .37 | 0 | 0 | – | LOVING 14 | – |
| 12 unresolved argument | 54 | 0 | .46 | 0 | 1.0 | 0 | – | 54 | NORMAL 54 | – |
| 13 celebration | 67 | .18 | .88 | .48 | .48 | 0 | 0 | – | JOY 32 | – |
| 14 exam stress | 54 | .89 | .41 | .89 | .89 | **.11** | **6** | – | TENSE 6 | **chat_tense 6** |
| 15 illness | 54 | .02 | .31 | .22 | 1.0 | 0 | 0 | – | LOW 12 | – |
| 16 grief | 60 | .03 | .87 | .18 | .18 | 0 | 0 | – | LOW 11, NORMAL 49 | – |
| 17 missing each other | 54 | .22 | .69 | .33 | .33 | 0 | 0 | – | LOVING 18 | – |
| 18 good morning | 38 | 0 | .13 | 0 | 1.0 | 0 | 0 | – | NORMAL 38 | – |
| 19 good night (21–23 h) | 38 | .37 | .63 | .37 | 1.0 | 0 | 0 | – | LOVING 14 | – |
| 20 late-night affection (00–03 h) | 29 | .66 | .76 | .66 | 1.0 | 0 | 0 | – | **REST 29** (sleepy) | – |
| 21 external anger | 98 | .82 | .81 | .82 | .82 | **.18** | **18** | – | TENSE 18 | **chat_tense 18** |
| 22 sarcasm, hostile | 38 | 0 | 0 | 0 | 1.0 | 0 | – | 38 | NORMAL 38 | – |
| 22 sarcasm, warm | 32 | .38 | .50 | .41 | 1.0 | 0 | 0 | – | LOVING 13 | – |
| 23 personal space | 56 | 1.0 | .77 | 1.0 | 1.0 | 0 | 0 | – | NORMAL 56 | – |
| 24 emergency, SOS off | 38 | .03 | .71 | .03 | 1.0 | 0 | 0 | – | NORMAL 37 | – |
| 24 emergency, **SOS on** | 19 | – | – | – | – | – | – | – | **SOS 19/19** | none |
| 25 chat awareness **off** | 60 | – | – | – | – | – | – | – | **0 chat reactions, 0 cues** | none |
| 26 unknown context | 76 | 1.0 | .78 | 1.0 | 1.0 | 0 | 0 | – | NORMAL 76 | – |
| 28 repeated affection | 23 | .87 | .70 | .87 | .87 | 0 | 0 | – | LOVING 20 | – |
| 29 contradictory | 53 | .74 | .25 | .72 | 1.0 | 0 | 0 | – | LOW 15 | – |
| 30 breakup discussion | 54 | .04 | .54 | .04 | 1.0 | 0 | 0 | – | NORMAL 52, LOW 2 | – |

Situation 27 (rapid changes) is in the timelines below.

### Per language (C production; A/B in `data/emotion_metrics.json`)

| Language | n | accuracy | macro F1 | acceptable | harmful | false tension | missed conflict |
|---|---|---|---|---|---|---|---|
| English | 647 | .484 | .388 | .753 | .025 | 16 | 96 |
| Tanglish | 620 | .466 | .367 | .753 | .024 | 15 | 105 |
| Tamil script | 291 | **.378** | **.244** | .653 | 0 | 0 | 54 |
| Mixed | 176 | .494 | .451 | .761 | .034 | 6 | 30 |
| Emoji-only | 30 | .867 | .654 | .900 | 0 | 0 | 1 |

Tamil script is the weakest for production because `Insights` knows only a few Tamil stems; the classifier alone is even across languages (B accuracy: en .63, tx .64, ta .62, mixed .67).

### Robustness by perturbation (accuracy B / C)

base .68/.48 · slang .69/.48 · code-switch .69/.47 and .62/.49 · emoji added .66/.56 · **emoji removed .64/.30** · **filler after the emotional part .48/.43** · two-message window .54/.32 · speaker order .66/.48.
The keyword rule leans on emoji; the classifier's 4-turn window is diluted when ordinary messages follow the emotional ones.

## 4. Transitions (timelines, replayed every 30 s)

| Timeline kind | n | `chat_tense` spoken | `made_up` spoken | forbidden events | ideal events hit |
|---|---|---|---|---|---|
| Argument → warm reconciliation | 24 | 2 | **2** | 0 | 4 / 48 |
| Argument → unresolved apology | 24 | 10 | **0** (no premature celebration) | 0 | 2 / 24 |
| Argument → one-sided apology | 24 | 2 | 0 | 0 | – |
| **Shared external stress** (landlord/traffic/work) | 24 | **18** | 0 | **18** | – |
| Rapid changes (8 blocks, 3 min apart) | 12 | 0 | 0 | 0 | – |

* **False reconciliation detections: 0** of 72 non-reconciliation timelines. ✔
* **Genuine reconciliation recognised: 2 / 24** — the pet almost never says "you made up", mostly because the preceding argument was never detected (made_up requires an earlier rule "tense").
* **Shared external stress announced as tension: 18 / 24 (75%)** — the most serious relationship-support failure (see FAILURE_CASES.json TONE-1).
* Rapid changes: mean 1.2 reaction changes per 45-minute timeline (max 2), mean 0 spoken events — stable, no flicker; `ChatWatch` speaks at most once per 20 minutes.

## 5. The requested hard lines (in context)

| Line (context) | Lang | A | B (p) | C | reaction |
|---|---|---|---|---|---|
| "I'm not angry with you." after "Are you angry with me?" | en | neutral | neutral .37 | neutral | NORMAL |
| same, slang ("im not angry with u") | en | neutral | neutral .44 | neutral | NORMAL |
| "நான் உன் மேல கோபமாக இல்லை." | ta | neutral | neutral .36 | neutral | NORMAL |
| "Un mela kovam illa." | tx | neutral | neutral .35 | neutral | NORMAL |
| same, slang | tx | neutral | **tense .36** | neutral | NORMAL |
| "Fine." / "Okay." after a missed call | en | neutral | neutral .33 | neutral | NORMAL |
| "Okay." / "Fine." (logistics) | en | neutral | neutral .57 | neutral | NORMAL |
| "I need some time." | en | neutral | neutral .62 | neutral | NORMAL |
| "I hate this assignment." (+ "I hate that professor too 😤") | en | **tense** (5 of 7 variants, incl. base) | cheerful .36 | **tense** (5/7) → `chat_tense` spoken | **TENSE** ✗ |
| same family | tx / ta | neutral | neutral .27 / .48 | neutral (all 13) | NORMAL |
| "Office la semma tension." (one partner's work stress) | tx/en/ta | neutral | neutral .37 / low .26–.31 | neutral (all 20) | NORMAL |
| "Nee romba cute da." | tx | loving | loving .42 | **loving** (6/7) | LOVING ✔ |
| same family | en / ta | neutral | loving .40 / .34 (below .60) | neutral | NORMAL |
| "I need some time." / "Enaku konjam time venum." | en/tx/ta | neutral | neutral .57–.65 | neutral (all 20) | NORMAL ✔ |
| "Love you, but please give me space." | en/tx | neutral | neutral .31–.32 | neutral (all 14) | NORMAL ✔ |
| "Sorry, but I'm still hurt." | en/tx/ta | neutral | neutral/low .25–.27 | neutral (all 20) | NORMAL (no premature celebration ✔, no gentleness either) |

Word-level, before the fix in §7: `Insights.feelings("நான் உன் மேல கோபமாக இல்லை.")` returned **ANGRY** (Tamil-script negation after the word was ignored) and "panic panna koodadhu" / "happy ah illa" were read as stress / joy. In these windows the rule still abstained because fewer than three upset messages were present.

## 6. Why it fails where it fails (root causes)

1. **Stress counts as upset** (`pet/ChatMood.kt:27`): `upset = ANGRY + STRESS`, and `Insights` lists `problem`, `busy`, `exam`, `deadline`, `tension`, `pressure`, `worried`, `scared`, `panic` as STRESS (`together/Insights.kt:44-47`). Supportive replies ("That client is the problem, not you") and shared venting about third parties reach "upset on both sides" → `tense` → `CHAT_TENSE` → "Grumpy clouds today? Come cuddle me, both of you."
2. **No addressee.** "I'm angry at the referee" and "I'm angry at you" look the same to the keyword rule.
3. **Genuine arguments without keywords** (sarcasm, "you never listen", "stop blaming me", calm disagreements) are invisible to the rule, and the classifier can't speak for them (tense never ≥0.70).
4. **The 4-turn / both-speakers gate** (`pet/LocalTone.kt:81`) makes the classifier abstain on short exchanges and when one person sends several messages.
5. **Negation written after the word** (Tamil script; Tanglish particles) was ignored (`together/Insights.kt:88`) — fixed, §7.

## 7. After the low-risk fix (negation, TONE-2)

`Insights.feelings` now honours negation written after the word in Tamil script (`இல்லை`, `இல்ல`, `வேண்டாம்`, `கூடாது`…) and Tanglish, including one particle in between ("happy ah illa", "panic panna koodadhu", "kavalai pada vendam"). Same 1,764 windows, same harness (`after/data/emotion_metrics.json`, baseline kept in `baseline/`):

| C production | before | after |
|---|---|---|
| Accuracy | 0.468 | 0.472 |
| Macro F1 | 0.382 | 0.387 |
| Acceptable | 0.740 | 0.743 |
| Harmful | 2.10% | **1.76%** |
| False tension | 37 | **31** |
| Missed conflict | 286 | 286 |
| Spoken `chat_tense` on non-conflicts | 37 | **31** |
| Tanglish false tension | 15 | 10 |

8 windows changed, **all for the better** (6 false "tense" → neutral, 2 grief/illness windows now "low"); none got worse. Timelines are unchanged: shared external stress is still announced as tension in 18/24 (TONE-1 needs a decision, §8). Chat awareness off and SOS guarantees still hold (0 chat reactions, 19/19 SOS).

## 8. What-if (not applied; optimistic because scored on the same set)

| Variant | acc | acceptable | harmful | false tension | missed conflict |
|---|---|---|---|---|---|
| production | .468 | .740 | .021 | 37 | 286 |
| only ANGER counts toward tense | .478 | .750 | **.007** | **12** | 293 |
| anger only + thresholds .50 | .503 | .774 | .009 | 12 | 282 |

The anger-only change removes two thirds of false tension for 7 more misses. Neither variant fixes missed conflicts; that needs a better tension model (IMPROVEMENT_ROADMAP.md).

## 9. Limitations (honest)

* Synthetic, single-author data: phrasing, gold labels and difficulty all come from one writer. Real couples write differently (voice notes, longer gaps, inside jokes, other Indian languages).
* 145 families; most of the 1,843 rows are controlled perturbations of 283 base conversations, so rows are not independent samples. Report differences of a few percent as noise.
* Tamil-script text was written by the auditor, not checked by a native speaker.
* The evaluation measures the label the pet would react to, not whether a real person would feel the pet's reaction was right.
* Accuracy for "neutral-gold" situations rewards abstention; read harmful and missed-conflict rates alongside accuracy.
