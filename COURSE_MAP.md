# Course map

**Course 9 of 12** · 120 minutes · 3 stages, 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

A model is like milk. It was good the day you bought it. Check the date.

## Stage 1: Know What You Shipped (45 min)

**Goal:** Write down every try, and name the one in use.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1.1 The Lab Notebook](stage-1/lesson-1-1/README.md)** | The Lost Recipe | 3 min | Ten runs and no notes. |
|  | Log a Run | 5 min | Save settings, scores, and the model with MLflow on your laptop. |
|  | Compare Fairly | 4 min | Same data, same test, and one change. |
|  | Lab and checkpoint | 13 min | Run five tries, log them, and pick one with a reason. |
| **[1.2 The Model Shelf](stage-1/lesson-1-2/README.md)** | Why Folders Fail | 3 min | model_final_v2_new is not a version. |
|  | Register and Label | 4 min | Version, card, and owner. |
|  | Follow the Trail | 4 min | From the live model back to its data and code. |
|  | Lab and checkpoint | 9 min | Register two versions and set the live one. |

## Stage 2: Watch It Work (50 min)

**Goal:** See trouble before your users do.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[2.1 The Health Monitor](stage-2/lesson-2-1/README.md)** | Two Kinds of Healthy | 4 min | Fast and up, but giving bad answers. |
|  | The Four Numbers | 5 min | Traffic, errors, speed, and how full it is. |
|  | Alerts People Trust | 4 min | Too many alarms, and nobody listens. |
|  | Lab and checkpoint | 12 min | Build a small dashboard from practice logs and write one alert. |
| **[2.2 The Weather Station](stage-2/lesson-2-2/README.md)** | Right in January, Wrong by June | 4 min | Watch a score slide over six months of practice data. |
|  | Measure the Shift | 5 min | Compare two charts, then use one number. |
|  | Retrain or Not? | 4 min | Drift is a sign to look, not an order to retrain. |
|  | Lab and checkpoint | 12 min | Find the month the data moved, then retrain and compare. |

## Stage 3: Release Safely & make ready (25 min)

**Goal:** Let a few people taste first, and keep a way back.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[3.1 The Test Kitchen](stage-3/lesson-3-1/README.md)** | Taste Before You Serve | 4 min | Shadow, canary, and full release. |
|  | Set the Rules First | 4 min | What must be true to go from 5% to 25% to 100%. |
|  | Go Back Fast | 4 min | Move the label back, and watch the cost. |
|  | Lab and checkpoint | 13 min | Run a practice canary, apply your rules, and roll it back. |

## The promise, and what proves it

> By the end, you track every experiment, watch a live model, notice when the world changes, release a new version safely, and go back when you need to.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1.1 | Log every run, and pick one with a reason | All five runs are logged, and make check passes. |
| 1.2 | Register versions, and name the live one | You can name the live model's data and code in under a minute, and make check passes. |
| 2.1 | Build a dashboard and an alert people trust | The alert fires on the real problem and stays quiet on the rest. make check passes. |
| 2.2 | Find drift, and retrain only if it helps | You name the right month and the cause, and make my-check passes. |
| 3.1 | Release to a few first, and go back fast | The bad version never passes 5%, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 04, 11–15 · ARK Lesson 11
