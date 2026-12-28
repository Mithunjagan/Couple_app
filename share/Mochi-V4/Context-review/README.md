# Reviewing Mochi’s reactions

These are blank review sheets with fictional messages. Never add a real conversation, identifying detail or free-text note. Keep all files local. Each reviewer should use a separate copy and work independently in languages they understand. Filter by language and leave unfamiliar rows blank. Preserve the original rows and the first three columns. Save as UTF-8 CSV.

* **training.csv** contains the 760 training examples. It excludes development and evaluation. The old labels are hidden.
* **evaluation.csv** contains 100 paired test examples. Keep these separate from training, examples used to write prompts, and model selection. Their current model scores have already been seen, so use fresh unseen cases before release.

Read the turns in order. Judge the situation at the end. If a sarcastic phrase, code switch or missing context makes a decision uncertain, use the uncertainty option. A single apology can leave a fight unresolved. Outside stress can make a partner sad even when the couple is getting along.

| Column | Choose one | How to decide |
|---|---|---|
| distress_target | none, partner, outside, both, unclear | Who or what is the distress aimed at? |
| relationship | ordinary, playful, affectionate, active_conflict, repair_attempt, mutual_repair, needs_space, unclear | Has each partner accepted a repair? Is someone requesting space? |
| feeling | neutral, happy, loving, hurt, angry, worried, mixed, unclear | Which emotion stands out at the end? |
| movement | idle, stay_still, quiet_company, gentle_nuzzle, hearts, happy_hop, unclear | What would feel welcome on screen? |
| speech | silent, gentle, playful, unclear | Would a comment be welcome? |
| natural | yes, no, unsure | Would people actually write this way? |

The movement names describe intended behavior. They do not assert that every animation is available in the app. Avoid taking sides, celebrating distress, or assuming a reply is required. Opt-out and SOS behavior should be tested separately in the app.

Validate a copy from the repository root with `python tools/pet_training/context/review.py training path/to/copy.csv` or use `evaluation` for the second sheet. The validator checks rows and vocabulary and reports incomplete cases. No sheet is automatically fed into the model. Compare independent reviews before using them, resolve disagreements with a fluent reviewer, and keep ambiguous cases available for testing uncertainty.
