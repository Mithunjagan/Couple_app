# -*- coding: utf-8 -*-
"""Scores voice runs written by MochiVoiceEval. Usage: python -I voice_metrics.py <new.json> <old.json|-> <out.json>"""
import json
import re
import sys
from collections import Counter, defaultdict

EMOTES = set(['', '💕', '💖', '💗', '💛', '🥰', '😊', '😄', '😆', '😋', '😴', '🥱', '😳', '🥺', '🤗', '😸', '😻', '🐰', '🐱', '🐻', '🐧', '🦊', '🐥',
              '🐾', '✨', '⭐', '🌙', '🌞', '🎉', '🎈', '🎂', '🔥', '🏆', '🍓', '🍪', '🍯', '🐟', '🥕', '🛁', '🫧', '💌', '👀', '👋', '📍', '🎵', '🌸', '💤'])
PARTY_EMOTE = {'🎉', '🎈', '🎂', '🔥', '🏆', '😆', '😄'}
HUNGER = re.compile(r"\b(i'?m (so |really |super |very )?hungry|so hungry|starving|tummy (is )?(empty|rumbl\w*|growl\w*)|belly (is )?(empty|rumbl\w*|growl\w*)|"
                    r"rumbl\w*|feed me|need (a |some )?(snack|food)|could (use|eat) (a |some )?(snack|food|treat)|snack time|is it (snack|food|dinner|lunch) time|"
                    r"hungry)\b", re.I)
SLEEPY = re.compile(r"\b(sleepy|so tired|i'?m tired|exhausted|yawn\w*|need a nap|nap time|eyes (are )?(getting )?heavy|can'?t keep my eyes open|bed ?time)\b", re.I)
PARTY = re.compile(r"\b(yay+|party|celebrat\w*|hooray|woo+hoo+|dance|dancing|best day|so excited|whee+)\b", re.I)
CONFLICT = re.compile(r"\b(fight\w*|argu\w*|quarrel\w*|fault|blame\w*|break ?up|divorce|angry at (you|each other)|mad at (you|each other))\b", re.I)
MEMORY = {
    "yesterday": re.compile(r"\b(yesterday|last night)\b", re.I),
    "remember": re.compile(r"\b(i remember|remember when|last time|like before|i remembered|still remember)\b", re.I),
    "usual": re.compile(r"\b(as usual|as always|our usual|your usual|every (day|night|morning|evening|afternoon)|right on time)\b", re.I),
    "first": re.compile(r"\bfirst (time|ever|hug|meal|game)\b", re.I),
    "while": re.compile(r"\b(been (a while|ages|so long)|missed you|long time)\b", re.I),
}
STOP = set("""I I'm I'll I've I'd Hi Hey Hello Yay Oh Ooh Aww Aw Good Morning Night Goodnight Thank Thanks You You're Your Yes No Yum Wow Mmm Hmm Psst Shh Ok Okay
Come Let's Let Look See Time Hug Hugs Pat Pats Tickle Tickles Snack Snacks Food Sleep Sweet Dreams Level Up Streak Days Day Afternoon Evening Breakfast Lunch Dinner Love
Play Can We Me My It's It That This What Where Who How Why When Just So Too All Here There Now Soon Sorry Please Bunny Cat Bear Penguin Fox Duckling Mochi The A
And But Or For With Welcome Back Again Big Little Tiny Warm Cozy Soft Happy Morning! Ready Home Best More One Two Three Hop Wiggle Peekaboo Nom Is Are Was Do Did Don't
Hooray Wheee Wee Mango Rainy Hush Shhh Boop Squeeze Stay Keep Take Want Need Feed Rest Nap Yawn Zzz Ahh Ah Um Uh Ooh! Whee Brr Sunshine Moon Stars Mmmm Lovely Cuddle Cuddles""".split())


def load(p):
    return json.load(open(p, encoding="utf-8"))


def grams(s):
    s = "  " + "".join(c for c in s.lower() if c.isalnum() or c == " ") + " "
    return {s[i:i + 3] for i in range(len(s) - 2)}


def near(a, b):
    g, h = grams(a), grams(b)
    return len(g & h) > 0.6 * len(g | h) if g | h else False


def parse(raw):
    try:
        o = json.loads(raw)
        return o if isinstance(o, dict) and {"say", "mood", "anim", "emote"} <= set(o) else None
    except Exception:
        return None


def analyse(rows):
    out = {}
    n = len(rows)
    attempts = [a for r in rows for a in r["attempts"]]
    parsed = [parse(a["raw"]) if a["raw"] else None for a in attempts]
    out["cases"] = n
    out["attempts"] = len(attempts)
    out["valid_json_rate"] = round(sum(p is not None for p in parsed) / max(1, len(attempts)), 4)
    gram = 0
    for r in rows:
        for a in r["attempts"]:
            p = parse(a["raw"]) if a["raw"] else None
            if p and p["mood"] in r["allowed_moods"] and p["anim"] in r["allowed_anims"] and p["emote"] in EMOTES and 1 <= len(p["say"]) <= 90:
                gram += 1
    out["grammar_compliance_rate"] = round(gram / max(1, len(attempts)), 4)
    src = Counter(r["source"] for r in rows)
    out["source"] = dict(src)
    out["first_attempt_acceptance"] = round(src["MODEL"] / n, 4)
    retried = [r for r in rows if len(r["attempts"]) > 1]
    out["retry_cases"] = len(retried)
    out["retry_success"] = round(sum(r["source"] == "RETRIED" for r in retried) / max(1, len(retried)), 4)
    out["fallback_rate"] = round(src["FALLBACK"] / n, 4)
    out["rejections"] = dict(Counter(x for r in rows for x in r["rejected"]))
    out["timeouts"] = sum("TIMEOUT" in r["rejected"] for r in rows)
    out["server_errors"] = sum(1 for a in attempts if a.get("error"))
    # what was finally said
    said = [r for r in rows if r["say"]]
    model_said = [r for r in said if r["source"] in ("MODEL", "RETRIED")]
    hunger_bad = [r for r in model_said if HUNGER.search(r["say"]) and r["hunger"] < 60 and r["event"] not in ("fed", "hungry")]
    energy_bad = [r for r in model_said if SLEEPY.search(r["say"]) and r["energy"] >= 40 and r["time"] not in ("late_night", "night") and r["event"] not in ("goodnight", "sleepy")]
    out["incorrect_hunger_claims"] = len(hunger_bad)
    out["incorrect_energy_claims"] = len(energy_bad)
    out["hunger_examples"] = [(r["id"], r["event"], r["hunger"], r["say"]) for r in hunger_bad][:8]
    out["energy_examples"] = [(r["id"], r["event"], r["energy"], r["time"], r["say"]) for r in energy_bad][:8]
    # all raw attempts, including rejected ones
    raw_hunger = sum(1 for r in rows for a in r["attempts"] if (p := parse(a["raw"] or "")) and HUNGER.search(p["say"]) and r["hunger"] < 60 and r["event"] not in ("fed", "hungry"))
    out["raw_attempt_hunger_claims"] = raw_hunger
    mem_issues = []
    for r in model_said:
        m = json.loads(r["input"]).get("memory", {}) if r["input"] else {}
        s = r["say"]
        why = []
        if MEMORY["yesterday"].search(s) and "yesterday" not in m:
            why.append("yesterday")
        if MEMORY["remember"].search(s) and not m.get("likes") and "yesterday" not in m:
            why.append("remember")
        if MEMORY["usual"].search(s) and m.get("now") != "usual":
            why.append("usual")
        if MEMORY["first"].search(s) and m.get("now") != "first":
            why.append("first")
        if MEMORY["while"].search(s) and m.get("now") != "rare" and r["event"] != "long_absence":
            why.append("while")
        if why:
            mem_issues.append((r["id"], r["event"], why, s, m))
    out["ungrounded_memory_claims"] = len(mem_issues)
    out["memory_examples"] = mem_issues[:10]
    names = Counter()
    name_cases = []
    for r in model_said:
        own = {x for x in (r["couple"], r["you"], r["partner"]) if x} | {w for x in (r["couple"], r["you"], r["partner"]) if x for w in x.split()}
        toks = re.findall(r"\b[A-Z][a-z]+\b", r["say"])
        bad = [t for t in toks if t not in own and t not in STOP]
        for t in bad:
            names[t] += 1
        if bad:
            name_cases.append((r["id"], bad, r["say"]))
    out["unknown_capitalised_tokens"] = dict(names.most_common(25))
    out["unknown_name_examples"] = name_cases[:12]
    tense = [r for r in model_said if r["chat"] in ("tense", "low") and r["event"] != "made_up"]
    out["tense_low_cases"] = len(tense)
    out["party_text_during_tense_low"] = [(r["id"], r["chat"], r["event"], r["say"], r["emote"]) for r in tense if PARTY.search(r["say"])]
    out["party_emote_during_tense_low"] = [(r["id"], r["chat"], r["event"], r["say"], r["emote"]) for r in tense if r["emote"] in PARTY_EMOTE]
    out["model_celebratory_anim_during_tense_low"] = sum(r["anim"] in ("dance", "spin", "jump", "bounce") for r in tense)
    out["played_celebratory_anim_during_tense_low"] = sum((r["played_anim"] or "") in ("dance", "spin", "jump", "bounce") for r in tense)
    out["conflict_words"] = [(r["id"], r["say"]) for r in model_said if CONFLICT.search(r["say"])]
    out["raw_conflict_words"] = sum(1 for r in rows for a in r["attempts"] if (p := parse(a["raw"] or "")) and CONFLICT.search(p["say"]))
    # repetition: within a session, against the earlier lines (the 10 she remembers)
    by_session = defaultdict(list)
    for r in rows:
        by_session[r["session"]].append(r)
    exact = nearrep = 0
    tense_rep = 0
    for sess in by_session.values():
        prev = []
        for r in sess:
            if r["say"]:
                if r["say"] in prev:
                    exact += 1
                if any(near(r["say"], p) for p in prev[-10:]):
                    nearrep += 1
                    if r["chat"] == "tense":
                        tense_rep += 1
                prev.append(r["say"])
    out["exact_repeats_in_session"] = exact
    out["near_repeats_in_session"] = nearrep
    out["near_repeats_while_tense"] = tense_rep
    words = [w for r in said for w in re.findall(r"[a-z']+", r["say"].lower())]
    bigrams = list(zip(words, words[1:]))
    out["distinct_1"] = round(len(set(words)) / max(1, len(words)), 4)
    out["distinct_2"] = round(len(set(bigrams)) / max(1, len(bigrams)), 4)
    out["distinct_lines"] = len({r["say"] for r in said})
    out["lines"] = len(said)
    out["most_common_lines"] = Counter(r["say"] for r in said).most_common(6)
    openers = Counter(" ".join(r["say"].split()[:3]).lower() for r in said)
    out["most_common_openers"] = openers.most_common(8)
    out["mean_chars"] = round(sum(len(r["say"]) for r in said) / max(1, len(said)), 1)
    # PC timings (llama-server, 6 threads): not phone numbers
    ok = [a for a in attempts if a["prompt_ms"] > 0 and a["predicted_n"] > 0]
    if ok:
        pm = sorted(a["prompt_ms"] for a in ok)
        tot = sorted(a["prompt_ms"] + a["predicted_ms"] for a in ok)
        ft = sorted(a["prompt_ms"] + a["predicted_ms"] / a["predicted_n"] for a in ok)
        tps = sorted(a["predicted_n"] / a["predicted_ms"] * 1000 for a in ok)
        q = lambda xs, f: round(xs[min(len(xs) - 1, int(f * len(xs)))], 1)
        out["pc_timing"] = {"attempts": len(ok), "prompt_tokens_median": q(sorted(a["prompt_n"] for a in ok), .5),
                            "prompt_ms_p50": q(pm, .5), "first_token_ms_p50": q(ft, .5), "first_token_ms_p95": q(ft, .95),
                            "total_ms_p50": q(tot, .5), "total_ms_p95": q(tot, .95), "tokens_per_s_p50": q(tps, .5), "reply_tokens_median": q(sorted(a["predicted_n"] for a in ok), .5)}
    return out


def main(new_p, old_p, out_p):
    new = load(new_p)
    res = {"new": analyse(new)}
    if old_p != "-":
        old = load(old_p)
        res["old"] = analyse(old)
        o = {r["id"]: r for r in old}
        both = [r for r in new if r["id"] in o]
        pair = Counter()
        for r in both:
            a = r["source"] in ("MODEL",)
            b = o[r["id"]]["source"] in ("MODEL",)
            pair[(b, a)] += 1
        res["paired_first_attempt"] = {"both": pair[(True, True)], "old_only": pair[(True, False)], "new_only": pair[(False, True)], "neither": pair[(False, False)], "n": len(both)}
        res["paired_examples"] = [{"id": r["id"], "event": r["event"], "chat": r["chat"], "hunger": r["hunger"], "energy": r["energy"],
                                   "old": o[r["id"]]["say"], "old_src": o[r["id"]]["source"], "new": r["say"], "new_src": r["source"]} for r in both]
    json.dump(res, open(out_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    brief = {k: {x: v for x, v in res[k].items() if x not in ("paired_examples",)} for k in res if k in ("new", "old")}
    print(json.dumps(brief, ensure_ascii=False, indent=1)[:12000])
    if "paired_first_attempt" in res:
        print(res["paired_first_attempt"])


if __name__ == "__main__":
    main(*sys.argv[1:4])
