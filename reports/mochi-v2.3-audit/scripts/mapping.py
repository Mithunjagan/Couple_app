# -*- coding: utf-8 -*-
"""Conversation -> detected emotion -> pet mood -> selected animation -> rendered behaviour, per situation, from the
harness outputs (predictions.jsonl + anim_decisions.json). Usage: python -I mapping.py <audit_dir>"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scenario_bank import CATS  # noqa: E402

FACE = {"TENSE": "WORRIED", "LOW": "SAD", "LOVING": "LOVING", "JOY": "HAPPY", "REST": "SLEEPY", "SOS": "CALM", "NORMAL": "(pet's own mood)"}


def main(audit):
    audit = Path(audit)
    sc = {json.loads(l)["id"]: json.loads(l) for l in open(audit / "data/scenarios.jsonl", encoding="utf-8")}
    pr = [json.loads(l) for l in open(audit / "data/predictions.jsonl", encoding="utf-8")]
    table = {(t["reaction"], t["request"]): t for t in json.load(open(audit / "data/anim_decisions.json", encoding="utf-8"))["resolve_table"]}
    lines = ["| Situation | n | Detected chat mood (production C) | Pet reaction / face | Entry move on change | 'Play' tap → played | 'Hug' tap → played (hearts?) | 3D clip for Play | Words reach voice as |",
             "|---|---|---|---|---|---|---|---|---|"]
    by = {}
    for p in pr:
        s = sc[p["id"]]
        by.setdefault(s["category"], []).append((s, p))
    for cat in sorted(by):
        rows = by[cat]
        c = Counter(p["C"] for _, p in rows)
        r = Counter(p["reaction"] for _, p in rows)
        top_r = r.most_common(1)[0][0]
        play = table[(top_r, "jump")]
        hug = table[(top_r, "heart_eyes")]
        entry = table[(top_r, "jump")]["entry"] or "—"
        entry_played = table[(top_r, entry)]["resolved"] if entry != "—" else "—"
        hearts = "no" if hug["quiet"] else "yes"
        detected = ", ".join(f"{k} {v}" for k, v in c.most_common(3))
        reacts = ", ".join(f"{k} {v}" for k, v in r.most_common(3))
        voice = ", ".join(f"{('none' if k == 'neutral' else k)}" for k, _ in c.most_common(2))
        title = CATS[cat][0] if cat in CATS else "analysis_disabled"
        lines.append(f"| {cat} {title} | {len(rows)} | {detected} | {reacts} → {FACE[top_r]} | {entry}→{entry_played} | jump→{play['resolved']} | heart_eyes→{hug['resolved']} ({hearts}) | {play['clip3d'] or 'live 2D-engine move'} | chat={voice} |")
    (audit / "data/mapping.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1])
