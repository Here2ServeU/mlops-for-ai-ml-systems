"""Put two models on the shelf, label them, and mark the one in use. It uses your notebook from Lesson 1.1."""
import json
import logging
import os
import sys
from pathlib import Path

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
import mlflow
from mlflow import MlflowClient

logging.getLogger("alembic").setLevel(logging.ERROR)
NAME = "pet-adoption"
if not Path("my-work/mlflow.db").exists():
    sys.exit("There's no notebook yet. Run my-work/five_runs.py from Lesson 1.1 first.")
mlflow.set_tracking_uri("sqlite:///my-work/mlflow.db")
client = MlflowClient()

if client.search_registered_models(f"name = '{NAME}'"):
    client.delete_registered_model(NAME)  # start with an empty shelf each time
client.create_registered_model(NAME)

runs = {run.info.run_name: run for run in mlflow.search_runs(experiment_names=["pets"], output_format="list")}
chosen = json.loads(Path("my-work/choice.json").read_text(encoding="utf-8"))["name"]


def put_on_shelf(run):
    version = client.create_model_version(NAME, source=f"{run.info.artifact_uri}/model.joblib", run_id=run.info.run_id)
    # Gap 1: label the version with its score. The run keeps its scores in run.data.metrics.
    client.set_model_version_tag(NAME, version.version, "f1", run.data.metrics["f1"])
    # Gap 2: label it with its data. The run keeps its tags in run.data.tags.
    client.set_model_version_tag(NAME, version.version, "data", run.data.tags["data"])
    client.set_model_version_tag(NAME, version.version, "code", "my-work/five_runs.py")
    return version.version


first = put_on_shelf(runs["try-1"])
best = put_on_shelf(runs[chosen])
# Gap 3: the label "champion" goes on the best version.
client.set_registered_model_alias(NAME, "champion", best)

live = client.get_model_version_by_alias(NAME, "champion")
print(f"live: {NAME} version {live.version}")
print(f"  score: F1 {live.tags['f1']}")
print(f"  data:  {live.tags['data']}")
print(f"  code:  {live.tags['code']}")
print(f"  run:   {client.get_run(live.run_id).info.run_name}")
