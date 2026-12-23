# Small projects (optional)

Each one takes 20 to 40 minutes. Save your files in `my-work/`.

## 1. See the notebook (after Lesson 1.1)

- [ ] Run `mlflow ui --backend-store-uri sqlite:///my-work/mlflow.db`
- [ ] Open <http://localhost:5000>, pick two runs, and press **Compare**.

**Check:** you can see which setting changed, and which score moved. Press **Ctrl+C** in the terminal to stop it. If port 5000 is
taken, add `--port 5050`.

## 2. An alert for the answers (after Lesson 2.1)

- [ ] Write a second alert that fires when the share of yes answers stays above 70% for three minutes.

**Check:** it fires once, near minute 52. The error alert says nothing about that problem. Why?

## 3. A stricter kitchen (after Lesson 3.1)

- [ ] Add a stage at 50% to `STAGES`, and make up its numbers in a copy of `data/releases.json`.
- [ ] Try `MAX_DROP = 0`.

**Check:** does the better soup still pass? Is that rule fair?
