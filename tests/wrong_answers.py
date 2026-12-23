"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1.1", "five_runs.py", "        mlflow.log_params(settings)\n", "", [False, True, True]),
    ("1.1", "five_runs.py", "It has the best F1 on the same hidden pets as the others.", "best", [True, True, False]),
    ("1.2", "shelf.py", '"champion", best)', '"champion", first)', [True, True, False]),
    ("1.2", "shelf.py", 'run.data.tags["data"]', '"pets"', [True, False, True]),
    ("2.1", "health.py", "in_a_row=3", "in_a_row=1", [True, True, False]),
    ("2.1", "health.py", "1 - len(good) / len(calls)", "len(good) / len(calls)", [False, True, False]),
    ("2.2", "drift.py", "max(moved, key=moved.get)", '"age_years"', [True, False, True]),
    ("2.2", "drift.py", "return new > old", "return True", [True, True, False]),
    ("3.1", "canary.py", 'group["seen"] < MIN_SEEN', "False", [True, True, False]),
    ("3.1", "canary.py", "new < old - MAX_DROP", "new < 0", [False, True, False]),
]
