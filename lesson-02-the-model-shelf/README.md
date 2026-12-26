# Lesson 2: The Model Shelf

20 minutes · free and offline, on your own computer

> **Core idea:** One shelf, clear labels, one in use.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What three things do you log? *(Settings, scores, and the model file.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A pharmacy keeps every bottle labeled: what it is, when it came, and whether it is approved. Nobody guesses.

**Your station:** the second one. You **label the carton**.

```text
write the recipe -> [LABEL THE CARTON] -> watch the fridge -> check the date -> let one table taste
```

**Three steps today:**

1. Put the model on the shelf
2. **Label it:** version, data, and score
3. Mark the one in use

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Why Folders Fail | 3 min |
| 2. Register and Label | 4 min |
| 3. Follow the Trail | 4 min |
| 4. Lab and checkpoint | 9 min |

---

## 1. Why Folders Fail (3 min)

Here's how most teams start:

**Guess first:** which of these files is live?

<!-- run -->
```bash
python lesson-02-the-model-shelf/demo/folders_fail.py
```

**You should see:**

```text
model_final.joblib
model_final_v2.joblib
model_final_v2_new.joblib
model_final_REAL.joblib
live: nobody knows
```

A file name isn't a version. Anyone can save over it. A **version** is a number that never changes. Version 2 is version 2
forever.

## New words

| Word | Plain words |
|---|---|
| **Registry** | The shelf for model versions |
| **Version** | A number that never changes |
| **Alias** | A movable label such as "champion" |

One more, for later in this lesson: **Lineage**: the trail from model back to data.

## 2. Register and Label (4 min)

A **registry** is the shelf for your models. Each version gets labels, like a pharmacy bottle: what it is, when it came and who
says it's good.

Then there's one special label that can move. MLflow calls it an **alias**. Ours is `champion`: the one in use.

**Guess first:** the label moves. Does the app's code change?

<!-- run -->
```bash
python lesson-02-the-model-shelf/demo/move_label.py
```

**You should see:**

```text
the app loads 'champion' and gets version 1 (trained in January, F1 0.41)
the app loads 'champion' and gets version 2 (trained in March, F1 0.46)
```

Look at what changed: the label. The app didn't change at all. It just asks for "champion".

## 3. Follow the Trail (4 min)

One day, someone will ask: "Why did it say no to my dog?" You need the trail:

**Guess first:** how many steps from the live label back to the data?

<!-- run -->
```bash
python lesson-02-the-model-shelf/demo/trail.py
```

**You should see:**

```text
label: champion -> version: 2 -> run: try-3 -> data: a836d137de71 -> code: commit 7f3c2a1
```

That trail is called **lineage**. It leads from the live model back to the data and the code that made it. If you can't walk it
in under a minute, your labels are missing something.

---

## Break it, then fix it

Do this after the lab. Put the label on the wrong bottle:

1. In `my-work/shelf.py`, change the last word of the `champion` line from `best` to `first`. Save, and run it.
2. Look at the score of the live model. It dropped to 0.214. The app would still run, with no error at all.
3. Follow the trail: which run is it? It says `try-1`, and that's not the one you picked.
4. Move the label back to `best`, and run it again.

## Lab (9 min)

**Your job:** Register two versions and set the live one.

Copy the half-done file. It uses your notebook from Lesson 1.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-the-model-shelf/practice/shelf.py my-work/` | `Copy-Item lesson-02-the-model-shelf/practice/shelf.py my-work/` |

Open `my-work/shelf.py`, and fill the three gaps:

- [ ] **Gap 1:** the version's score, from its own run.
- [ ] **Gap 2:** the version's data, from its own run.
- [ ] **Gap 3:** which version is the champion?

```bash
python my-work/shelf.py
```

**You should see:** the live model, with its score, its data, its code and its run.

Now time yourself. "What's live, and what data did it learn from?" Can you answer in under a minute?

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - The Model Shelf
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `There's no notebook yet` | The shelf needs your runs from Lesson 1 | Run `my-work/five_runs.py` first. Or: `python course.py catch-up 2`, and copy the file |
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `KeyError: 'f1'` | One run was logged with no score | The run has no score. Finish gap 2 in Lesson 1, and run it again |
| `KeyError: 'data'` | You're looking in the wrong place | It's a tag, not a metric. Look in `run.data.tags` |

## Self-check

1. Why use a label like "champion"?
2. What should never change once saved?

<details><summary>Answers</summary>

1. You can change models without changing the app.
2. A version.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Open a kitchen cupboard. Which jar has no label? What would you need to write on it?

## Your win

**You know what is live.** Next: watch it work.

Go to **[Lesson 3: The Health Monitor](../lesson-03-the-health-monitor/README.md)**.

---

📚 Part of **MLOps for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
