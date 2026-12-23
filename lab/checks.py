"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
from lab.base import probe, read_json, run, throwaway, why

NEXT = "AI Agents for AI/ML Systems"

NOTEBOOK = """
import logging, os
os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
import mlflow
logging.disable(logging.CRITICAL)
mlflow.set_tracking_uri("sqlite:///my-work/mlflow.db")
client = mlflow.MlflowClient()
runs = mlflow.search_runs(experiment_names=["pets"], output_format="list")
"""
READ_RUNS = NOTEBOOK + """
print(json.dumps([{"id": r.info.run_id, "name": r.info.run_name, "done": r.info.status == "FINISHED", "params": len(r.data.params),
  "f1": r.data.metrics.get("f1"), "data": r.data.tags.get("data"),
  "files": [f.path for f in client.list_artifacts(r.info.run_id)]} for r in runs]))
"""
READ_SHELF = NOTEBOOK + """
versions = client.search_model_versions("name = 'pet-adoption'")
live = client.get_model_version_by_alias("pet-adoption", "champion")
by_id = {r.info.run_id: r for r in runs}
print(json.dumps({"count": len(versions), "live": live.version, "live_f1": by_id[live.run_id].data.metrics["f1"],
  "best_f1": max(r.data.metrics["f1"] for r in runs),
  "labels": [{"f1": v.tags.get("f1") == str(by_id[v.run_id].data.metrics["f1"]), "data": v.tags.get("data") == by_id[v.run_id].data.tags["data"],
              "code": bool(v.tags.get("code"))} for v in versions]}))
"""


def check_runs(work):
    from lab.pets import fingerprint
    with throwaway(work) as folder:
        (folder / "my-work/mlflow.db").unlink(missing_ok=True)
        done = run(["my-work/five_runs.py"], folder)
        runs, _ = probe(folder, READ_RUNS)
        choice = read_json(folder / "my-work/choice.json") or {}
    runs = runs or []
    best = max(runs, key=lambda r: r["f1"] or 0, default={"f1": None, "id": None})
    return [
        (len(runs) == 5 and all(r["done"] and r["params"] >= 2 and r["f1"] is not None for r in runs),
         f"The notebook should hold five finished runs, each with its settings and its F1.{why(done)}"),
        (len(runs) == 5 and all("model.joblib" in r["files"] and r["data"] == fingerprint() for r in runs),
         f"Every run should keep its model file, and use the same data.{why(done)}"),
        (best["f1"] is not None and any(r["id"] == choice.get("run_id") and r["f1"] == best["f1"] for r in runs)
         and len(str(choice.get("why", "")).replace("_", "").split()) >= 5,
         f"Pick the run with the best F1, and give a reason of at least five words.{why(done)}"),
    ]


def check_shelf(work):
    with throwaway(work) as folder:
        first = run(["my-work/five_runs.py"], folder) if (folder / "my-work/five_runs.py").exists() else None
        done = run(["my-work/shelf.py"], folder)
        seen, _ = probe(folder, READ_SHELF)
    note = " Finish Lesson 1.1 first." if first is None or first.returncode else why(done)
    seen = seen or {"count": 0, "labels": [], "live_f1": 0, "best_f1": 1}
    return [
        (seen["count"] == 2, f"The shelf should hold two versions.{note}"),
        (bool(seen["labels"]) and all(all(label.values()) for label in seen["labels"]),
         f"Each version's labels should match its own run: the score, the data and the code.{note}"),
        (seen["live_f1"] == seen["best_f1"], f"The champion label should sit on the version with the best F1.{note}"),
    ]


HEALTH = """
from health import alert, by_minute, read_log
lines = by_minute(read_log())
def hour(bad):
    return [{"minute": m, "errors": 0.5 if m in bad else 0.0} for m in range(60)]
print(json.dumps({"lines": lines, "fired": alert(lines), "blips": alert(hour({5, 9, 10, 30})),
                  "twice": alert(hour({10, 11, 12, 13, 40, 41, 42})), "patient": alert(hour(range(20, 30)), in_a_row=5)}))
"""


def check_health(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, HEALTH)
    seen = seen or {"lines": [], "fired": [], "blips": None, "twice": [], "patient": []}
    lines = {line["minute"]: line for line in seen["lines"]}
    ok = len(lines) == 60
    return [
        (ok and 0.3 <= lines[40]["errors"] <= 0.7 and lines[5]["errors"] < 0.1 and lines[40]["traffic"] == 20,
         f"The error share should be high in minute 40, and close to 0 in minute 5.{why(done)}"),
        (ok and lines[55]["yes"] == 1 and lines[5]["yes"] < 0.5, f"The share of yes answers jumps to 100% near the end. Count only the good calls.{why(done)}"),
        (len(seen["fired"]) == 1 and 38 <= seen["fired"][0] <= 46 and seen["blips"] == [] and seen["twice"] == [12, 42] and seen["patient"] == [24],
         f"The alert should fire once for each real problem, and stay quiet for one or two bad minutes.{why(done)}"),
    ]


DRIFT = """
from drift import find_drift, gate
from lab.months import MONTHS, load
real = load()
calm = {m: real["Jan"] for m in MONTHS}
moved = dict(calm, Mar=[dict(p, kind="dog") for p in real["Jan"]])
print(json.dumps({"real": find_drift(real), "calm": find_drift(calm), "moved": find_drift(moved),
                  "gate": [bool(gate(0.5, 0.6)), bool(gate(0.6, 0.5)), bool(gate(0.5, 0.5))]}))
"""


def check_drift(work):
    with throwaway(work) as folder:
        done = run(["my-work/drift.py"], folder)
        found = read_json(folder / "my-work/drift.json") or {}
        seen, _ = probe(folder, DRIFT)
    seen = seen or {"real": [], "calm": [1], "moved": [], "gate": []}
    return [
        (seen["real"] == ["Apr", "age_years"], f"Compare each month with January. Name the first month that moved, and the column that moved most.{why(done)}"),
        (seen["calm"] == [None, None] and seen["moved"] == ["Mar", "kind"], f"I tried data that never moved, and data where another column moved in March.{why(done)}"),
        (seen["gate"] == [True, False, False] and found.get("ship") is True and found["new"] > found["old"],
         f"The gate should say yes only when the new score is higher.{why(done)}"),
    ]


CANARY = """
from canary import release
def group(seen, old, new): return {"seen": seen, "old_right": old, "new_right": new}
good = {"dog": group(100, 80, 85), "cat": group(100, 80, 78)}
late = {"dog": group(100, 80, 85), "cat": group(100, 80, 60)}
few = {"dog": group(100, 80, 85), "cat": group(10, 8, 9)}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    real = {name: release(t) for name, t in json.load(open("data/releases.json", encoding="utf-8")).items()}
    made = [release({"5": good, "25": good}), release({"5": good, "25": late}), release({"5": few, "25": good})]
print(json.dumps({"real": real, "made": made}))
"""


def check_canary(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, CANARY)
    real, made = (seen["real"], seen["made"]) if seen else ({}, [{}, {}, {}])
    return [
        (real.get("new-soup") == {"reached": 5, "live": 1}, f"The new soup fails for one group. It should never pass 5%, and version 1 stays live.{why(done)}"),
        (real.get("better-soup") == {"reached": 100, "live": 2} == made[0], f"A good release should reach 100%, and version 2 becomes the champion.{why(done)}"),
        (made[1] == {"reached": 25, "live": 1} and made[2] == {"reached": 5, "live": 1},
         f"I tried a release that fails at 25%, and one with too few visitors to judge. Both should stop.{why(done)}"),
    ]


LESSONS = {
    "1.1": ("The Lab Notebook", "log every run, and pick one with a reason", ["five_runs.py"], check_runs),
    "1.2": ("The Model Shelf", "register versions, and name the live one", ["shelf.py"], check_shelf),
    "2.1": ("The Health Monitor", "build a dashboard and an alert people trust", ["health.py"], check_health),
    "2.2": ("The Weather Station", "find drift, and retrain only if it helps", ["drift.py"], check_drift),
    "3.1": ("The Test Kitchen", "release to a few first, and go back fast", ["canary.py"], check_canary),
}
