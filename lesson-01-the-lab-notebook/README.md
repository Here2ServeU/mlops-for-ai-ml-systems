# Lesson 1: The Lab Notebook

25 minutes · free and offline, on your own computer

> **Core idea:** If you didn't write it down, it didn't happen.

**Before you start:** finish [START-HERE.md](../START-HERE.md). Open the course in VS Code, then open its terminal.
In the terminal, look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** How do you compare two models fairly? *(Same data, same test, same score.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You made the best soup of your life. A friend asks for the recipe. You tried ten versions, and you can't
remember which one it was.

**Your station:** the first one. You **write down the recipe**.

```text
[WRITE THE RECIPE] -> label the carton -> watch the fridge -> check the date -> let one table taste
```

**Three steps today:**

1. Log the settings
2. Log the score
3. Compare, then choose

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. The Lost Recipe | 3 min |
| 2. Log a Run | 5 min |
| 3. Compare Fairly | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. The Lost Recipe (3 min)

You tried ten versions last week. One was great.

**Guess first:** you have ten scores. Can you rebuild the best one?

<!-- run -->
```bash
python lesson-01-the-lab-notebook/demo/lost_recipe.py
```

**You should see:**

```text
scores: 0.424 0.454 0.437 0.46 0.463 0.407 0.401 0.484 0.426 0.423
best: 0.484
settings of the best one: ???
```

You know it scored 0.484. You can't make it again. That happens to real teams, with real money.

## New words

| Word | Plain words |
|---|---|
| **Experiment** | One question you are testing |
| **Run** | One try |
| **Parameter** | A setting you chose |

Two more, for later in this lesson: **Metric**: a score. **MLflow**: a tool that keeps the notebook.

## 2. Log a Run (5 min)

**MLflow** is a lab notebook that never forgets. Each try is a **run**. A run keeps three things:

| Log this | Like | Example |
|---|---|---|
| **Parameters** | The recipe's amounts | `salt = 2` |
| **Metrics** | The taste score | `taste = 0.8` |
| **Files** | The dish itself | The model file |

**Guess first:** what three things will the notebook keep?

<!-- run -->
```bash
python lesson-01-the-lab-notebook/demo/one_run.py
```

**You should see:**

```text
name:    try-1
setting: {'salt': '2'}
score:   {'taste': 0.8}
files:   ['recipe.txt']
```

Runs that answer the same question go in one **experiment**. Everything stays on your laptop, in one small file.

*(The first run takes a few seconds. MLflow is setting up its notebook.)*

## 3. Compare Fairly (4 min)

A comparison is fair when only **one thing** changed. Check three things:

1. **Same data.** We log a fingerprint of the file. Change one letter in the file, and the fingerprint changes.
2. **Same test.** The same hidden pets, every time.
3. **One change.** Change two settings at once, and you won't know which one helped.

---

## Break it, then fix it

Run B looks better. Is it?

<!-- run -->
```bash
python lesson-01-the-lab-notebook/demo/unfair.py
```

**You should see:**

```text
run A, on the hard test: 5 of 8 right
run B, on the easy test: 7 of 8 right
```

1. Open `lesson-01-the-lab-notebook/demo/unfair.py`. Change `SAME_TEST = False` to `SAME_TEST = True`. Save, and run it.

**You should see:**

```text
run A, on the hard test: 5 of 8 right
run B, on the hard test: 3 of 8 right
```

B only won because its test was easier. Put `False` back.

## Lab (13 min)

**Your job:** Run five tries, log them, and pick one with a reason.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-01-the-lab-notebook/practice/five_runs.py my-work/` | `Copy-Item lesson-01-the-lab-notebook/practice/five_runs.py my-work/` |

Open `my-work/five_runs.py`, and fill the four gaps:

- [ ] **Gap 1:** log the settings.
- [ ] **Gap 2:** log the F1 score.
- [ ] **Gap 3:** save the model file with the run.
- [ ] **Gap 4:** your reason, in at least five words.

```bash
python my-work/five_runs.py
```

**You should see:** five runs with their settings and scores, and then your pick. Want to see the notebook in your browser? It's
the first [small project](../projects/README.md).

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 1` | `make my-check LESSON=1` |

**You should see:**

```text
Lesson 1 - The Lab Notebook
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `No module named 'mlflow'` | Python can't find MLflow | You're outside the box. Turn on `.venv`, then install the requirements |
| `log_metric() missing 1 required positional argument` | The score has a name but no number | It needs a name and a number: `"f1"`, then `f1` |
| `PermissionError` on `mlflow.db` | Another program is using the file | Something has the notebook open. Close `mlflow ui`, and try again |

## Self-check

1. What makes a comparison fair?
2. What three things do you log?

<details><summary>Answers</summary>

1. The same data and the same score.
2. Settings, scores, and the model file.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Ask them to make you the same sandwich as last time. What would they need to have written down?

## Your win

**You can find any run.** Next: decide which one goes live.

Go to **[Lesson 2: The Model Shelf](../lesson-02-the-model-shelf/README.md)**.

---

📚 Part of **MLOps for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
