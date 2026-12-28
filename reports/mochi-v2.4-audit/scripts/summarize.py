"""Regenerate the small comparison from the three saved Kotlin runs."""
from collections import Counter
from pathlib import Path
import json
import xml.etree.ElementTree as ET

base = Path(__file__).resolve().parents[1]
def read(file):
    return json.loads(file.read_text(encoding="utf8"))

def rows(file):
    return [json.loads(line) for line in file.read_text(encoding="utf8").splitlines()]

def snapshot(where):
    d = where / "data"
    report = read(d / "emotion_metrics.json")
    s = report["C"]
    scenarios = rows(base / "data/scenarios.jsonl")
    preds = {x["id"]: x for x in rows(d / "predictions.jsonl")}
    assert len(scenarios) == len(preds) == report["counts"]["all"]
    scored = [r for r in scenarios if r["notices"] and not r["sos"]]
    assert len(scored) == s["n"]
    conflicts = [r for r in scored if r["gold"] == "tense"]
    hits = sum(preds[r["id"]]["C"] == "tense" for r in conflicts)
    assert hits == len(conflicts) - s["missed_conflict"]
    return dict(
        counts=report["counts"], accuracy=s["accuracy"], macro_f1=s["macro_f1"],
        acceptable=s["acceptable_rate"], neutral=s["neutral_rate"],
        inappropriate=sum(preds[r["id"]]["C"] in r["harmful"] for r in scored),
        conflicts=len(conflicts), detected=hits, false_tension=s["false_tension"],
        cues=report["C_cue"], false_tension_cues=report["spoken_false_tension"],
        strict_by_language={k:v["C"]["accuracy"] for k,v in report["by_lang"].items()},
        disabled=report["notices_off"], sos=report["sos_active"], parity=report["parity"],
        timelines={k:{f:v[f] for f in ("chat_tense","made_up","forbidden_hits","ideal_hits")}
                   for k,v in report["timelines"].items()})

results = {key:snapshot(folder) for key,folder in [
    ("baseline",base.parent / "mochi-v2.3-audit/after"),
    ("debug",base),("experiment",base / "candidate")]}
tests = [ET.parse(file).getroot() for file in
         (base.parents[1] / "app/build/test-results/testDebugUnitTest").glob("TEST*.xml")]
assert tests
results["junit"] = {k:sum(int(s.get(k)) for s in tests) for k in ("tests","skipped","failures","errors")}
decisions = read(base/"data/anim_decisions.json")
results["animation"] = {k:decisions[k] for k in ("combinations","violations","csv_rows")}
results["animation"]["clips"] = read(base/"data/anim_dynamics.json")["clips3d"]
sim = read(base/"data/personality_sim.json")
days = [d for c in sim for d in c["days"] if not d.get("skipped")]
results["memory"] = dict(couples=len(sim),active_days=len(days),
    matches=sum(d["memory"] == d["memory_full"] for d in days),
    no_partner_events=[c["couple"] for c in sim if c["memory_partner_events"] == 0])
voice = read(base/"data/voice-fresh.json")
results["voice_cpu"] = dict(attempts=len(voice), accepted=sum(v["accepted"] for v in voice),
                            rejected=dict(Counter(v["rejection"] for v in voice if not v["accepted"])))
results["apk"] = read(base/"apk.json")
(base/"summary.json").write_text(json.dumps(results,indent=2),encoding="utf8")
print(json.dumps({k:results[k] for k in ("junit","memory","voice_cpu")}))
