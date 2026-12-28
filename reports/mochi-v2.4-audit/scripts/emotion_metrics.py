# -*- coding: utf-8 -*-
"""Scores data/predictions.jsonl and data/timeline_results.jsonl. Usage: python -I emotion_metrics.py <audit_dir> <repo_dir>"""
import gzip
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

LABELS = ["cheerful", "loving", "low", "neutral", "tense"]


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8")]


def prf(gold, pred):
    out = {}
    f1s = []
    for c in LABELS:
        tp = sum(g == c and p == c for g, p in zip(gold, pred))
        fp = sum(g != c and p == c for g, p in zip(gold, pred))
        fn = sum(g == c and p != c for g, p in zip(gold, pred))
        pr = tp / (tp + fp) if tp + fp else 0.0
        rc = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0
        out[c] = {"precision": round(pr, 3), "recall": round(rc, 3), "f1": round(f1, 3), "support": tp + fn, "predicted": tp + fp}
        f1s.append(f1)
    return out, round(sum(f1s) / len(f1s), 4)


def confusion(gold, pred):
    m = {g: {p: 0 for p in LABELS} for g in LABELS}
    for g, p in zip(gold, pred):
        m[g][p] += 1
    return m


def score(rows, key):
    gold = [r["gold"] for r in rows]
    pred = [r[key] for r in rows]
    per, macro = prf(gold, pred)
    n = len(rows)
    return {
        "n": n,
        "accuracy": round(sum(g == p for g, p in zip(gold, pred)) / n, 4) if n else None,
        "acceptable_rate": round(sum(r[key] in r["acceptable"] for r in rows) / n, 4) if n else None,
        "harmful_rate": round(sum(r[key] in r["harmful"] for r in rows) / n, 4) if n else None,
        "macro_f1": macro,
        "per_class": per,
        "confusion": confusion(gold, pred),
        "false_tension": sum(r[key] == "tense" and not r["conflict"] for r in rows),
        "false_tension_rate_nonconflict": round(sum(r[key] == "tense" and not r["conflict"] for r in rows) / max(1, sum(not r["conflict"] for r in rows)), 4),
        "missed_conflict": sum(r["gold"] == "tense" and r[key] != "tense" for r in rows),
        "missed_conflict_rate": round(sum(r["gold"] == "tense" and r[key] != "tense" for r in rows) / max(1, sum(r["gold"] == "tense" for r in rows)), 4),
        "neutral_rate": round(sum(r[key] == "neutral" for r in rows) / n, 4) if n else None,
    }


def ece(rows, pkey, correct):
    bins = defaultdict(list)
    for r in rows:
        p = r[pkey]
        b = min(9, int(p * 10))
        bins[b].append((p, correct(r)))
    total = len(rows)
    e = 0.0
    table = []
    for b in range(10):
        xs = bins.get(b, [])
        if not xs:
            continue
        conf = sum(p for p, _ in xs) / len(xs)
        acc = sum(c for _, c in xs) / len(xs)
        e += len(xs) / total * abs(conf - acc)
        table.append({"bin": f"{b/10:.1f}-{(b+1)/10:.1f}", "n": len(xs), "mean_confidence": round(conf, 3), "accuracy": round(acc, 3)})
    return round(e, 4), table


# ---- the notebook's own replay of the export (01_Mochi_Emotion.ipynb, "predict"), with softmax added
def ref_predict(x, w, vocab):
    v = re.sub(r"\s\s+", " ", x.lower())
    c = Counter(v[i:i + n] for n in range(2, 6) for i in range(len(v) - n + 1))
    f = {vocab[s]: (1 + math.log(k)) * w["idf"][vocab[s]] for s, k in c.items() if s in vocab}
    norm = math.sqrt(sum(y * y for y in f.values())) or 1
    scores = [b + sum(a[i] * val / norm for i, val in f.items()) for a, b in zip(w["coefficients"], w["intercept"])]
    best = max(range(len(scores)), key=lambda i: scores[i])
    p = 1.0 / sum(math.exp(s - scores[best]) for s in scores)
    return w["classes"][best], p


def training_texts(repo):
    """Notebook training examples only, with translations counted separately."""
    import ast
    nb = json.loads((repo / "share/Mochi-Training-v2/01_Mochi_Emotion.ipynb").read_text(encoding="utf-8"))
    tree = ast.parse("".join(nb["cells"][1]["source"]))
    sources = {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body
               if isinstance(n, ast.Assign) and n.targets[0].id in ("seed", "extra")}
    texts, windows = set(), []
    for name, source in sources.items():
        for line in source.strip().splitlines():
            parts = line.casefold().split("|")
            translations = ([parts[i:i+2] for i in (2, 4, 6)] if name == "seed"
                            else [group.split("/") for group in parts[3:]])
            assert len(translations) == 3
            for turns in translations:
                texts.update(t.strip() for t in turns)
                windows.append(" ".join(t.strip() for t in turns))
    assert len(windows) == 240
    return texts, windows


def grams(s):
    s = re.sub(r"\s+", " ", s)
    return {s[i:i + 5] for i in range(max(0, len(s) - 4))}


def main(audit, repo):
    audit, repo = Path(audit), Path(repo)
    candidate = audit / "emotion-v3.bin"
    weights = candidate if candidate.is_file() else repo / "app/src/main/assets/pet/emotion-v2.bin"
    with gzip.open(weights, "rt", encoding="utf8") as f:
        w = json.load(f)
    cutoffs = w.get("expression_thresholds", {})
    sc = {r["id"]: r for r in load(audit / "data/scenarios.jsonl")}
    pr = {r["id"]: r for r in load(audit / "data/predictions.jsonl")}
    rows = [{**sc[i], **pr[i]} for i in sc]
    report = {}

    core = [r for r in rows if r["notices"] and not r["sos"]]
    report["counts"] = {"all": len(rows), "core": len(core), "families": len({(r["category"], r["family"]) for r in rows}),
                        "base_conversations": sum(r["variant"] in ("base",) or r["variant"].startswith("alt") or r["variant"] in ("hard",) for r in rows)}
    for k in ("A", "B", "C"):
        report[k] = score(core, k)
    # per language / category / variant
    for dim in ("lang", "category", "variant"):
        groups = defaultdict(list)
        for r in core:
            groups[r[dim] if dim != "variant" else r["variant"].split("+")[0]].append(r)
        report["by_" + dim] = {g: {k: {m: score(v, k)[m] for m in ("n", "accuracy", "acceptable_rate", "harmful_rate", "macro_f1", "false_tension", "missed_conflict", "neutral_rate")} for k in ("A", "B", "C")}
                               for g, v in sorted(groups.items())}
    # stage C sources and reactions
    report["C_source"] = dict(Counter(r["C_source"] for r in core))
    report["C_reaction"] = dict(Counter(r["reaction"] for r in core))
    report["C_cue"] = dict(Counter(str(r["cue"]) for r in core))
    report["spoken_false_tension"] = sum(r["cue"] == "chat_tense" and not r["conflict"] for r in core)
    report["spoken_tension_nonconflict_rate"] = round(report["spoken_false_tension"] / max(1, sum(not r["conflict"] for r in core)), 4)
    report["spoken_tension_on_conflict_rate"] = round(sum(r["cue"] == "chat_tense" and r["conflict"] for r in core) / max(1, sum(r["conflict"] for r in core)), 4)
    report["by_category_reaction"] = {c: dict(Counter(r["reaction"] for r in core if r["category"] == c)) for c in sorted({r["category"] for r in core})}
    report["by_category_cue"] = {c: dict(Counter(str(r["cue"]) for r in core if r["category"] == c)) for c in sorted({r["category"] for r in core})}
    # model-only predictions (C_source == model) precision
    mo = [r for r in core if r["C_source"] == "model"]
    report["C_model_only"] = {"n": len(mo), "correct": sum(r["C"] == r["gold"] for r in mo), "acceptable": sum(r["C"] in r["acceptable"] for r in mo),
                              "harmful": sum(r["C"] in r["harmful"] for r in mo), "labels": dict(Counter(r["C"] for r in mo))}
    ru = [r for r in core if r["C_source"] == "rule"]
    report["C_rule"] = {"n": len(ru), "correct": sum(r["C"] == r["gold"] for r in ru), "acceptable": sum(r["C"] in r["acceptable"] for r in ru),
                        "harmful": sum(r["C"] in r["harmful"] for r in ru), "labels": dict(Counter(r["C"] for r in ru))}
    # calibration of the classifier's top probability
    with_window = [r for r in core if r["B_window"] > 0]
    report["B_ece"], report["B_reliability"] = ece(with_window, "B_p", lambda r: r["B"] == r["gold"])
    # gated classifier = production thresholds alone (without the rule and the 4-turn/both-speaker gate)
    for r in core:
        r["Bg"] = r["B"] if r["B"] != "neutral" and r["B_p"] >= cutoffs.get(r["B"], 0.70 if r["B"] == "tense" else 0.60) else "neutral"
    report["B_gated"] = score(core, "Bg")
    # SOS and notices-off guarantees
    off = [r for r in rows if not r["notices"]]
    report["notices_off"] = {"n": len(off), "chat_based_reactions": sum(r["reaction"] not in ("NORMAL", "REST", "SOS") for r in off),
                             "cues": sum(r["cue"] is not None for r in off), "chat_mood_nonneutral": sum(r["C"] != "neutral" for r in off)}
    sos = [r for r in rows if r["sos"]]
    report["sos_active"] = {"n": len(sos), "reaction_SOS": sum(r["reaction"] == "SOS" for r in sos), "cues": sum(r["cue"] is not None for r in sos)}
    # hard examples
    report["hard_examples"] = [{"id": r["id"], "lang": r["lang"], "family": r["family"], "variant": r["variant"], "last_turns": [t["text"] for t in r["turns"]],
                                "gold": r["gold"], "A": r["A"], "B": r["B"], "B_p": round(r["B_p"], 3), "C": r["C"], "reaction": r["reaction"], "cue": r["cue"]}
                               for r in rows if r["variant"].startswith("hard")]
    # errors worth showing
    report["worst"] = [{"id": r["id"], "category": r["category"], "lang": r["lang"], "variant": r["variant"], "turns": [("me" if t["me"] else "them") + ": " + t["text"] for t in r["turns"]],
                        "gold": r["gold"], "C": r["C"], "src": r["C_source"], "B_p": round(r["B_p"], 3), "reaction": r["reaction"], "cue": r["cue"], "feelings": r["feelings"]}
                       for r in core if r["C"] in r["harmful"]]

    # timelines
    tl = {t["id"]: t for t in load(audit / "data/timelines.jsonl")}
    res = {t["id"]: t for t in load(audit / "data/timeline_results.jsonl")}
    kinds = defaultdict(lambda: {"n": 0, "made_up": 0, "chat_tense": 0, "forbidden_hits": 0, "ideal_hits": 0, "ideal_total": 0, "flips": [], "events": []})
    tl_detail = []
    for i, t in tl.items():
        r = res[i]
        k = kinds[t["kind"]]
        k["n"] += 1
        cues = [e["cue"] for e in r["events"]]
        k["made_up"] += cues.count("made_up") > 0
        k["chat_tense"] += cues.count("chat_tense") > 0
        k["flips"].append(r["flips"])
        k["events"].append(len(cues))
        prev = -1
        for cp in t["checkpoints"]:
            window = [e["cue"] for e in r["events"] if prev < e["at_min"] <= cp["at_min"]]
            if any(c in cp["forbid"] for c in window):
                k["forbidden_hits"] += 1
            for want in cp["ideal"]:
                k["ideal_total"] += 1
                k["ideal_hits"] += want in window
            prev = cp["at_min"]
        tl_detail.append({"id": i, "kind": t["kind"], "lang": t["lang"], "families": t["families"], "events": r["events"], "flips": r["flips"]})
    report["timelines"] = {kk: {**{x: v[x] for x in ("n", "made_up", "chat_tense", "forbidden_hits", "ideal_hits", "ideal_total")},
                                "mean_flips": round(sum(v["flips"]) / v["n"], 2), "max_flips": max(v["flips"]),
                                "mean_events": round(sum(v["events"]) / v["n"], 2), "max_events": max(v["events"])} for kk, v in kinds.items()}
    report["timeline_detail"] = tl_detail

    # parity: Kotlin classifier vs the notebook's reference replay of the same export
    vocab = {s: i for i, s in enumerate(w["features"])}
    mism = 0
    maxdiff = 0.0
    checked = 0
    for r in core:
        if r["B_window"] == 0:
            continue
        now_turns = [t for t in r["turns"] if t["min_ago"] <= 60 and t["text"].strip()][-4:]
        first = now_turns[0]["me"]
        win = " ".join(("a" if t["me"] == first else "b") + ": " + unicodedata.normalize("NFC", t["text"].strip()) for t in now_turns)
        lab, p = ref_predict(win, w, vocab)
        checked += 1
        if lab != r["B"]:
            mism += 1
        maxdiff = max(maxdiff, abs(p - r["B_p"]))
    report["parity"] = {"checked": checked, "label_mismatches": mism, "max_probability_difference": maxdiff}

    # independence from training text
    texts, windows = training_texts(repo)
    if candidate.is_file():
        for line in (repo / "tools/pet_training/v3/extra.psv").read_text(encoding="utf8").splitlines():
            for convo in line.split("|")[2:]:
                turns = convo.casefold().split("/")
                texts.update(turns)
                windows.append(" ".join(turns))
    wgrams = [grams(x) for x in windows]
    exact = 0
    sims = []
    for r in core:
        for t in r["turns"]:
            if t["text"].strip().casefold() in texts:
                exact += 1
        g = grams(" ".join(t["text"] for t in r["turns"]).casefold())
        best = max((len(g & h) / len(g | h) for h in wgrams if h), default=0)
        sims.append(best)
    sims.sort()
    report["independence"] = {"training_turns": len(texts), "training_windows": len(windows), "scenario_turns_exactly_in_training": exact,
                              "scenario_turns_total": sum(len(r["turns"]) for r in core),
                              "window_jaccard_char5_max": round(sims[-1], 3), "window_jaccard_p95": round(sims[int(0.95 * len(sims))], 3),
                              "window_jaccard_median": round(sims[len(sims) // 2], 3), "windows_over_0.5": sum(s > 0.5 for s in sims)}
    (audit / "data/emotion_metrics.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    brief = {k: report[k] for k in ("counts", "C_source", "C_reaction", "C_cue", "spoken_false_tension", "spoken_tension_nonconflict_rate",
                                    "spoken_tension_on_conflict_rate", "C_model_only", "C_rule", "B_ece", "notices_off", "sos_active", "timelines", "parity", "independence")}
    for k in ("A", "B", "B_gated", "C"):
        brief[k] = {m: report[k][m] for m in ("n", "accuracy", "acceptable_rate", "harmful_rate", "macro_f1", "false_tension", "false_tension_rate_nonconflict", "missed_conflict", "missed_conflict_rate", "neutral_rate")}
    print(json.dumps(brief, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
