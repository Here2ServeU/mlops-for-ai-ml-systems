"""Five tries, all written down in the lab notebook. Then pick one, and say why."""
import json
import logging
import os
import sys; sys.path.insert(0, ".")  # find the lab folder
from pathlib import Path

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
import joblib
import mlflow
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

from lab.pets import fingerprint, load, split

logging.getLogger("alembic").setLevel(logging.ERROR)
TRIES = [  # C is how freely the model may learn. weight is how much each rare "yes" counts.
    {"C": 1.0, "weight": 1}, {"C": 1.0, "weight": 2}, {"C": 1.0, "weight": 4}, {"C": 0.01, "weight": 4}, {"C": 1.0, "weight": 8}]

NOTEBOOK = Path("my-work/mlflow.db")
NOTEBOOK.unlink(missing_ok=True)  # start with an empty notebook each time
mlflow.set_tracking_uri(f"sqlite:///{NOTEBOOK.as_posix()}")
mlflow.create_experiment("pets", artifact_location=Path("my-work/mlartifacts").resolve().as_uri())
mlflow.set_experiment("pets")

X, y, X_check, y_check = split(*load())
results = []
for number, settings in enumerate(TRIES, 1):
    with mlflow.start_run(run_name=f"try-{number}") as run:
        model = LogisticRegression(C=settings["C"], class_weight={0: 1, 1: settings["weight"]}, max_iter=1000).fit(X, y)
        f1 = round(float(f1_score(y_check, model.predict(X_check))), 3)
        # Gap 1: log the settings. mlflow.log_params takes a dictionary.
        mlflow.log_params(settings)
        # Gap 2: log the score. mlflow.log_metric takes a name, "f1", and a number.
        mlflow.log_metric("f1", f1)
        mlflow.set_tag("data", fingerprint())  # which data did this run use?
        joblib.dump(model, "my-work/model.joblib")
        # Gap 3: save the model file with the run. mlflow.log_artifact takes the file's path.
        mlflow.log_artifact("my-work/model.joblib")
        results.append({"run_id": run.info.run_id, "name": f"try-{number}", "f1": f1, **settings})
        print(f"try-{number}  C={settings['C']:<5} weight={settings['weight']}  F1 {f1:.3f}")

best = max(results, key=lambda row: row["f1"])
# Gap 4: say why, in your own words. Write at least five words.
why = "It has the best F1 on the same hidden pets as the others."
Path("my-work/choice.json").write_text(json.dumps({"run_id": best["run_id"], "name": best["name"], "why": why}, indent=2), encoding="utf-8")
print(f"I pick {best['name']}: {why}")
