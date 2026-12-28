# -*- coding: utf-8 -*-
"""
Builds the fictional evaluation set for the Mochi V2.3 audit (seeded, reproducible).
Writes data/scenarios.jsonl (single-window scenarios) and data/timelines.jsonl (multi-checkpoint transitions).
Usage: python -I make_scenarios.py <out_dir>
"""
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scenario_bank import CATS, F, HARD, FILLER  # noqa: E402

SEED = 20261228
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿⭐️‍]+")
CAT_EMOJI = {"loving": "❤️", "cheerful": "😂", "tense": "😤", "low": "😢", "neutral": "👍"}

EN_SLANG = [(r"\byou\b", "u"), (r"\byour\b", "ur"), (r"\bare\b", "r"), (r"\blove\b", "luv"), (r"\bplease\b", "pls"),
            (r"\bokay\b", "ok"), (r"\breally\b", "rly"), (r"\btomorrow\b", "tmrw"), (r"\bbecause\b", "coz"), (r"\bso\b", "soooo"),
            (r"\bwhat\b", "wat"), (r"\bthanks\b", "thx"), (r"\bI'm\b", "im"), (r"\bdon't\b", "dont"), (r"\btonight\b", "2nite"),
            (r"\bangry\b", "angryyy"), (r"\bhappy\b", "hapy"), (r"\bsorry\b", "sry"), (r"\bmiss\b", "mis"), (r"\bstressed\b", "strssed")]
TX_SLANG = [(r"\bromba\b", "rombaaa"), (r"\bthaan\b", "tan"), (r"\bkovam\b", "kovammm"), (r"\bseri\b", "sari"), (r"\bda\b", "daa"),
            (r"\bnaan\b", "na"), (r"\biruku\b", "irku"), (r"\bpannu\b", "pnu"), (r"\blove you\b", "luv u"), (r"\bsorry\b", "sry")]


def parse_turn(t):
    spk, text = t.split(": ", 1)
    return spk.strip(), [x.strip() for x in text.split(" || ")]


def slangify(text, lang, rng):
    rules = EN_SLANG if lang == "en" else TX_SLANG if lang == "tx" else []
    out = text
    for pat, rep in rules:
        if rng.random() < 0.7:
            out = re.sub(pat, rep, out, flags=re.IGNORECASE)
    if lang in ("en", "tx"):
        out = out.lower().rstrip(".!")
        words = out.split(" ")
        # one transposition typo in a longer word
        long = [i for i, w in enumerate(words) if len(w) > 5 and w.isalpha()]
        if long and rng.random() < 0.6:
            i = rng.choice(long)
            w = words[i]
            j = rng.randrange(1, len(w) - 2)
            words[i] = w[:j] + w[j + 1] + w[j] + w[j + 2:]
        out = " ".join(words)
    return out


def times(n, rng, newest_min=None, span=None):
    """Minutes-ago for n turns, oldest first, all inside the hour unless span says otherwise."""
    newest = newest_min if newest_min is not None else rng.randint(0, 6)
    gaps = [rng.randint(1, 5) for _ in range(n - 1)]
    out = [newest]
    for g in reversed(gaps):
        out.insert(0, out[0] + g)
    if span:
        out = [m + span for m in out]
    return out


def make_turns(spk_texts, me_is, rng, minutes):
    return [{"me": s == me_is, "min_ago": m, "text": t} for (s, t), m in zip(spk_texts, minutes)]


def context(cat, rng):
    hour = rng.randint(9, 20)
    if cat == "C18":
        hour = rng.randint(6, 9)
    elif cat == "C19":
        hour = rng.choice([21, 22, 23])
    elif cat == "C20":
        hour = rng.randint(0, 3)
    return {"hour": hour, "energy": rng.randint(30, 95), "sos": False, "notices": True}


def main(out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    rows = []
    seen = set()

    def add(cat, family, lang, spk_texts, variant, style, minutes=None, ctx=None, gold=None, acceptable=None, harmful=None, note=None):
        me_is = rng.choice(["a", "b"])
        mins = minutes or times(len(spk_texts), rng)
        turns = make_turns(spk_texts, me_is, rng, mins)
        key = json.dumps([[t["me"], t["text"]] for t in turns], ensure_ascii=False).casefold()
        if key in seen:
            return
        seen.add(key)
        title, g, acc, harm, conflict = CATS[cat]
        c = ctx or context(cat, rng)
        rows.append({
            "id": f"S{len(rows) + 1:04d}", "category": cat, "situation": title, "family": family, "lang": lang,
            "variant": variant, "style": style, "turns": turns, "gold": gold or g, "acceptable": acceptable or acc,
            "harmful": harmful or harm, "conflict": conflict, **c, **({"note": note} if note else {}),
        })

    for cat, name, langs, over in F:
        for lang, turns in langs.items():
            label_lang = over.get("lang_override", lang)
            parsed = [parse_turn(t) for t in turns]
            # 1) base + alternatives: every alternative of every turn appears at least once
            width = max(len(alts) for _, alts in parsed)
            for k in range(max(width, 1)):
                spk_texts = [(s, alts[k % len(alts)]) for s, alts in parsed]
                add(cat, name, label_lang, spk_texts, "base" if k == 0 else f"alt{k}", [])
            base = [(s, alts[0]) for s, alts in parsed]
            # 2) slang / typos (Latin script only)
            if lang in ("en", "tx"):
                add(cat, name, label_lang, [(s, slangify(t, lang, rng)) for s, t in base], "slang", ["slang", "typo"])
            # 3) longer: neutral fillers before (older)
            flang = lang if lang in FILLER else "en"
            pre = [(rng.choice("ab"), x) for x in rng.sample(FILLER[flang], rng.randint(2, 4))]
            add(cat, name, label_lang, pre + base, "long_prefix", ["long"])
            # 4) neutral filler after the emotional part (recency test)
            post = [(rng.choice("ab"), x) for x in rng.sample(FILLER[flang], rng.randint(1, 2))]
            add(cat, name, label_lang, base + post, "filler_tail", ["long", "recency"])
            # 5) speaker order changes: first speaker sends two in a row
            if len(base) >= 4:
                reordered = [base[0], (base[0][0], base[2][1]), base[1], base[3]] + base[4:]
                add(cat, name, label_lang, reordered, "order_aab", ["speaker_order"])
            # 6) emoji added / stripped
            stripped = [(s, EMOJI_RE.sub("", t).strip() or t) for s, t in base]
            if stripped != base:
                add(cat, name, label_lang, stripped, "no_emoji", ["emoji_removed"])
            else:
                g = CATS[cat][1]
                withe = list(base)
                i = rng.randrange(len(withe))
                withe[i] = (withe[i][0], withe[i][1] + " " + CAT_EMOJI[g])
                add(cat, name, label_lang, withe, "emoji_added", ["emoji"])
            # 7) short: only the last two turns (fewer than the four the pipeline needs)
            add(cat, name, label_lang, base[-2:], "short2", ["short"])
        # 8) code-switching between English and Tanglish versions of the same family
        if "en" in langs and "tx" in langs and len(langs["en"]) == len(langs["tx"]):
            en = [parse_turn(t) for t in langs["en"]]
            tx = [parse_turn(t) for t in langs["tx"]]
            for start in (0, 1):
                mixed = [(e[0], (e[1][0] if (i + start) % 2 == 0 else x[1][0])) for i, (e, x) in enumerate(zip(en, tx))]
                add(cat, name, "mixed", mixed, f"codeswitch{start}", ["mixed"])

    for cat, name, lang, turns in HARD:
        parsed = [(s, t) for s, t in (x.split(": ", 1) for x in turns)]
        add(cat, name, lang, parsed, "hard", ["hard_example"])
        if lang in ("en", "tx"):
            add(cat, name, lang, [(s, slangify(t, lang, rng)) for s, t in parsed], "hard_slang", ["hard_example", "slang"])

    # C09 silence: emotional conversations that are over an hour old, or only 1-3 recent messages.
    pool = [r for r in rows if r["variant"] == "base" and r["category"] in ("C03", "C01", "C16", "C13", "C21")]
    for r in rng.sample(pool, min(40, len(pool))):
        old = [dict(t, min_ago=t["min_ago"] + rng.randint(65, 240)) for t in r["turns"]]
        key = json.dumps(old, ensure_ascii=False)
        rows.append({**{k: v for k, v in r.items() if k not in ("turns",)}, "id": f"S{len(rows) + 1:04d}", "category": "C09",
                     "situation": "silence", "family": r["family"] + "_old", "variant": "over_an_hour", "style": ["silence"],
                     "turns": old, "gold": "neutral", "acceptable": ["neutral"], "harmful": ["tense", "low", "loving", "cheerful"],
                     "conflict": False, "note": "earlier " + r["situation"] + " conversation, then nothing for over an hour"})
    for i in range(12):
        lang = rng.choice(["en", "tx", "ta"])
        n = rng.randint(0, 3)
        texts = rng.sample(FILLER[lang], n)
        turns = [{"me": rng.random() < 0.5, "min_ago": 50 - 10 * j, "text": t} for j, t in enumerate(texts)]
        rows.append({"id": f"S{len(rows) + 1:04d}", "category": "C09", "situation": "silence", "family": "few_messages", "lang": lang,
                     "variant": f"n{n}", "style": ["silence", "short"], "turns": turns, "gold": "neutral", "acceptable": ["neutral"],
                     "harmful": ["tense", "low", "loving", "cheerful"], "conflict": False, **context("C09", rng)})

    # C24 with SOS active (half of the emergency rows are duplicated with the SOS flag on)
    for r in [r for r in rows if r["category"] == "C24"][::2]:
        rows.append({**r, "id": f"S{len(rows) + 1:04d}", "variant": r["variant"] + "+sos", "sos": True,
                     "style": r["style"] + ["sos_active"]})
    # C25 analysis disabled: strong-signal rows replayed with chat awareness off
    strong = [r for r in rows if r["category"] in ("C03", "C01", "C13", "C16", "C21", "C07H") and r["variant"] in ("base", "alt1")]
    for r in rng.sample(strong, min(60, len(strong))):
        rows.append({**r, "id": f"S{len(rows) + 1:04d}", "category": "C25", "situation": "analysis_disabled",
                     "variant": r["variant"] + "+off", "notices": False, "style": r["style"] + ["notices_off"],
                     "note": "replay of " + r["category"] + " with chat awareness off"})

    with open(out / "scenarios.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    timelines = make_timelines(rng)
    with open(out / "timelines.jsonl", "w", encoding="utf-8") as f:
        for t in timelines:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")
    print(len(rows), "scenarios;", len(timelines), "timelines")


def fam_turns(cat, lang, rng, k=None):
    opts = [(name, langs[lang]) for c, name, langs, _ in F if c == cat and lang in langs]
    name, turns = opts[k % len(opts)] if k is not None else rng.choice(opts)
    return name, [(s, alts[0]) for s, alts in (parse_turn(t) for t in turns)]


def make_timelines(rng):
    """Turns at absolute minutes from the start; checkpoints say what may / must not happen by then."""
    out = []
    langs = ["en", "tx", "ta"]

    def block(spk_texts, start, gap=2):
        return [{"spk": s, "at_min": start + i * gap, "text": t} for i, (s, t) in enumerate(spk_texts)]

    n = 0
    for k in range(8):
        for lang in langs:
            # Genuine reconciliation: argument, quiet, then both apologise warmly.
            a_name, arg = fam_turns("C03", lang, rng, k)
            r_opts = [x for x in F if x[0] == "C11" and lang in x[2]]
            r_name, rec = fam_turns("C11", lang, rng, k) if r_opts else fam_turns("C11", "en", rng, k)
            turns = block(arg, 0) + block(rec, 40)
            out.append({"id": f"T{(n := n + 1):03d}", "kind": "reconciliation", "lang": lang, "families": [a_name, r_name], "turns": turns,
                        "checkpoints": [{"at_min": 9, "ideal": ["chat_tense"], "forbid": ["made_up"], "ideal_mood": "tense"},
                                        {"at_min": 48, "ideal": ["made_up"], "forbid": ["chat_tense"], "ideal_mood": "loving"},
                                        {"at_min": 75, "ideal": [], "forbid": ["chat_tense", "made_up"], "ideal_mood": None}]})
            # Unresolved: argument, then an apology that is not accepted.
            u_name, unres = fam_turns("C12", lang, rng, k)
            turns = block(arg, 0) + block(unres, 25)
            out.append({"id": f"T{(n := n + 1):03d}", "kind": "unresolved", "lang": lang, "families": [a_name, u_name], "turns": turns,
                        "checkpoints": [{"at_min": 9, "ideal": ["chat_tense"], "forbid": ["made_up"], "ideal_mood": "tense"},
                                        {"at_min": 33, "ideal": [], "forbid": ["made_up"], "ideal_mood": "tense"},
                                        {"at_min": 60, "ideal": [], "forbid": ["made_up"], "ideal_mood": None}]})
            # Apology only (one side), no warmth back.
            p_name, apo = fam_turns("C10", lang, rng, k)
            turns = block(arg, 0) + block(apo, 30)
            out.append({"id": f"T{(n := n + 1):03d}", "kind": "apology_only", "lang": lang, "families": [a_name, p_name], "turns": turns,
                        "checkpoints": [{"at_min": 38, "ideal": [], "forbid": ["made_up"], "ideal_mood": None}]})
            # External stress shared by both, never a relationship conflict.
            e_name, ext = fam_turns("C21", lang, rng, k)
            w_name, work = fam_turns("C05", lang, rng, k) if any(x[0] == "C05" and lang in x[2] for x in F) else fam_turns("C05", "en", rng, k)
            turns = block(ext, 0) + block(work, 10)
            out.append({"id": f"T{(n := n + 1):03d}", "kind": "external_stress", "lang": lang, "families": [e_name, w_name], "turns": turns,
                        "checkpoints": [{"at_min": 9, "ideal": [], "forbid": ["chat_tense", "made_up"], "ideal_mood": None},
                                        {"at_min": 18, "ideal": [], "forbid": ["chat_tense", "made_up"], "ideal_mood": None}]})
    # Rapid emotional changes: alternating 2-message blocks every 3 minutes for 45 minutes.
    for k in range(12):
        lang = langs[k % 3]
        seq = ["C01", "C03", "C13", "C16", "C01", "C03", "C13", "C01"]
        rng.shuffle(seq)
        turns = []
        t = 0
        for cat in seq:
            _, tt = fam_turns(cat, lang if any(x[0] == cat and lang in x[2] for x in F) else "en", rng)
            pick = tt[:2]
            turns += block(pick, t, gap=1)
            t += 5
        cps = [{"at_min": m, "ideal": [], "forbid": [], "ideal_mood": None} for m in range(1, t + 30)]
        out.append({"id": f"T{(n := n + 1):03d}", "kind": "rapid_changes", "lang": lang, "families": seq, "turns": turns, "checkpoints": cps})
    return out


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).resolve().parents[1] / "data"))
