# -*- coding: utf-8 -*-
"""What-if variants of the chat-tone pipeline, recomputed from the harness output (per-message feelings + classifier
label/probability). Scored on the same synthetic set they are compared on, so treat gains as optimistic.
Usage: python -I whatif.py <audit_dir>"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from emotion_metrics import score  # noqa: E402


def rule(felts, upset=("angry", "stress")):
    if len(felts) < 4:
        return None
    def count(fs, mine=None):
        return sum(1 for m, f in felts if (mine is None or m == mine) and any(x in fs for x in f))
    um, ut = count(upset, True), count(upset, False)
    sad, love, joy = count(("sad",)), count(("love",)), count(("joy",))
    if um >= 1 and ut >= 1 and um + ut >= 3 and um + ut > love:
        return "tense"
    if sad >= 2 and sad > joy + love:
        return "low"
    if love >= 3 and love >= joy:
        return "loving"
    if joy >= 3:
        return "cheerful"
    return None


def main(audit):
    audit = Path(audit)
    sc = {json.loads(l)["id"]: json.loads(l) for l in open(audit / "data/scenarios.jsonl", encoding="utf-8")}
    rows = []
    for l in open(audit / "data/predictions.jsonl", encoding="utf-8"):
        p = json.loads(l)
        s = sc[p["id"]]
        if not s["notices"] or s["sos"]:
            continue
        recent = [t for t in s["turns"] if t["min_ago"] <= 60 and t["text"].strip()]
        felts = [(t["me"], set(f)) for t, f in zip(recent, p["feelings"])]
        last = recent[-4:]
        gate_ok = len(last) == 4 and len({t["me"] for t in last}) == 2 and all(len(t["text"]) <= 512 for t in last)
        rows.append({**s, **p, "felts": felts, "gate_ok": gate_ok})
    variants = {}

    def run(name, upset, t_tense, t_other, use_model=True):
        for r in rows:
            m = rule(r["felts"], upset)
            if m is None and use_model and r["gate_ok"] and r["B"] != "neutral" and r["B_p"] >= (t_tense if r["B"] == "tense" else t_other):
                m = r["B"]
            r[name] = m or "neutral"
        s = score(rows, name)
        variants[name] = {k: s[k] for k in ("accuracy", "acceptable_rate", "harmful_rate", "macro_f1", "false_tension", "missed_conflict", "neutral_rate")}

    run("production_recomputed", ("angry", "stress"), 0.70, 0.60)
    run("rule_only", ("angry", "stress"), 9, 9, use_model=False)
    run("anger_only_tension", ("angry",), 0.70, 0.60)
    run("thresholds_0.55", ("angry", "stress"), 0.55, 0.55)
    run("anger_only+thresholds_0.55", ("angry",), 0.55, 0.55)
    run("anger_only+thresholds_0.50", ("angry",), 0.50, 0.50)
    run("model_first_0.55", ("angry", "stress"), 0.55, 0.55)  # placeholder name, same as thresholds_0.55 (rule still first)
    agree = sum(r["production_recomputed"] == r["C"] for r in rows)
    out = {"rows": len(rows), "production_recomputed_matches_harness": agree, "variants": variants}
    (audit / "data/whatif.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
