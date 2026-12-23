"""Log one run with MLflow, in a throwaway folder, and read it back."""
import os
import tempfile

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
import mlflow  # noqa: E402

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
    mlflow.set_tracking_uri(f"sqlite:///{folder}/notebook.db")
    mlflow.create_experiment("soup", artifact_location=f"file:///{folder.replace(os.sep, '/').lstrip('/')}/files")
    mlflow.set_experiment("soup")
    with mlflow.start_run(run_name="try-1") as run:
        mlflow.log_param("salt", 2)
        mlflow.log_metric("taste", 0.8)
        mlflow.log_text("carrots, salt, water", "recipe.txt")
    page = mlflow.get_run(run.info.run_id)
    print("name:   ", page.info.run_name)
    print("setting:", page.data.params)
    print("score:  ", page.data.metrics)
    print("files:  ", [file.path for file in mlflow.MlflowClient().list_artifacts(run.info.run_id)])
