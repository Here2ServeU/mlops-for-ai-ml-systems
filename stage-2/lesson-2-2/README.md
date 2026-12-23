# Lesson 2.2: The Weather Station

**Stage 2: Watch It Work** · 25 minutes · free and offline, on your own computer

> **Core idea:** The model didn't change. The world did.

**Remember this?** The service is up. Is the model fine? *(You can't tell without checking its answers.)*

## The story

You pack for summer in January and look silly. The clothes are fine. The season changed.

## The three steps

| Step | What you do |
|---|---|
| **1.** | Compare today's data with the training data |
| **2.** | Find out why it moved |
| **3.** | Retrain only if it helps |

## New words

| Word | Plain words |
|---|---|
| **Data drift** | The inputs changed |
| **Concept drift** | The right answer changed |
| **Baseline** | What normal looked like |
| **Retraining** | Teaching the model again |

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Right in January, Wrong by June | 4 min |
| 2. Measure the Shift | 5 min |
| 3. Retrain or Not? | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. Right in January, Wrong by June (4 min)

This model learned in January. Nobody has touched it since.

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/sliding_score.py
```

**You should see:**

```text
Feb  F1 0.80  ########################
Mar  F1 0.76  #######################
Apr  F1 0.27  ########
May  F1 0.21  ######
Jun  F1 0.31  #########
```

It was good for two months. Then it fell off a cliff in April. The code is the same, and so is the model. **The world changed.**

In real life, this is hard to see. You need the true answers to get a score, and they often come weeks later. So you watch the
**inputs** too, because you have those right away.

## 2. Measure the Shift (5 min)

Look at the ages in January, your **baseline**, and then in April:

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/two_charts.py
```

**You should see:**

```text
Jan
   0 to  3   65%  ####################
   4 to  7   35%  ##########
   8 to 11    0%  
  12 to 15    0%  
Apr
   0 to  3   22%  #######
   4 to  7   26%  ########
   8 to 11   28%  ########
  12 to 15   24%  #######
```

In April, a partner shelter began sending older pets. The model had never seen a pet over 6.

| Name | What changed | Here |
|---|---|---|
| **Data drift** | The inputs | More old pets |
| **Concept drift** | The right answer | A new program helps old pets find homes fast |

Two charts are easy to compare by eye. For a hundred columns, you want **one number** for each. Ours is called PSI. Zero means
nothing moved. Above 0.2 means: take a look.

## 3. Retrain or Not? (4 min)

Drift is a sign to **look**. It's not an order to retrain. Ask three questions first:

1. **Is the data broken?** A sensor, a form or a file format may have changed. Fix that first.
2. **Does it hurt the score?** Sometimes the inputs move, and the answers stay right.
3. **Is the new model really better?** Test the old one and the new one on the same recent pets.

Only then, ship it. That last question is a **gate**.

---

## Break it, then fix it

Someone swapped the yes and no answers in the new data. Watch what retraining does:

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/broken_data.py
```

**You should see:**

```text
old model: F1 0.31
new model: F1 0.16
gate: STOP. Keep the old one
```

The new model is worse, and the gate stopped it. Without the gate, you'd have shipped it, because "retraining is good".

1. Open `stage-2/lesson-2-2/demo/broken_data.py`. Change `BROKEN = True` to `BROKEN = False`. Save, and run it.
2. With good data, the new model wins, and the gate lets it through. Put `True` back.

## Lab (12 min)

**Your job:** Find the month the data moved, then retrain and compare.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-2/lesson-2-2/practice/drift.py my-work/` | `Copy-Item stage-2/lesson-2-2/practice/drift.py my-work/` |

Open `my-work/drift.py`, and fill the three gaps:

- [ ] **Gap 1:** how far a column moved between January and this month. Use `shift`.
- [ ] **Gap 2:** the column that moved the most.
- [ ] **Gap 3:** the gate.

```bash
python my-work/drift.py
```

**You should see:** the month, the column, and two scores on the June pets.

Can you say why it moved, in one sentence? The answer is in section 2, not in the code. Code finds **when** and **what**. People
find **why**.

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=2.2` | `python course.py my-check 2.2` |

**You should see:**

```text
Lesson 2.2 - The Weather Station
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search the file for `____` |
| `shift( ) missing 1 required positional argument` | It needs three things: the old pets, the new pets and the column |
| `TypeError: 'dict_values'` | `max(moved, key=moved.get)` gives you the name with the biggest value |
| "I tried data that never moved" | Let the code decide. Don't type in the month or the column |

## Self-check

1. Drift is high but the score is steady. Retrain?
2. Why does the true answer often come late?

<details><summary>Answers</summary>

1. Not always. Look into it first.
2. You may wait weeks to learn what really happened.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Look outside. What would you wear today that you wouldn't wear in six months? Did your clothes change?

## Your win

**You can see change coming.** Next: release without fear.

Go to **[Lesson 3.1: The Test Kitchen](../../stage-3/lesson-3-1/README.md)**.

---

📚 Part of **MLOps for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
