# Course map

**Course 9 of 12** · 120 minutes · 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

A model is like milk. It was good the day you bought it. Check the date.

```text
write the recipe -> label the carton -> watch the fridge -> check the date -> let one table taste
```

**25 + 20 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge, in [START-HERE.md](START-HERE.md), are outside the clock.

## The lessons

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1 The Lab Notebook](lesson-01-the-lab-notebook/README.md)** | The Lost Recipe | 3 min | Ten runs and no notes. |
|  | Log a Run | 5 min | Save settings, scores, and the model with MLflow on your laptop. |
|  | Compare Fairly | 4 min | Same data, same test, and one change. |
|  | Lab and checkpoint | 13 min | Run five tries, log them, and pick one with a reason. |
| **[2 The Model Shelf](lesson-02-the-model-shelf/README.md)** | Why Folders Fail | 3 min | model_final_v2_new is not a version. |
|  | Register and Label | 4 min | Version, card, and owner. |
|  | Follow the Trail | 4 min | From the live model back to its data and code. |
|  | Lab and checkpoint | 9 min | Register two versions and set the live one. |
| **[3 The Health Monitor](lesson-03-the-health-monitor/README.md)** | Two Kinds of Healthy | 4 min | Fast and up, but giving bad answers. |
|  | The Four Numbers | 5 min | Traffic, errors, speed, and how full it is. |
|  | Alerts People Trust | 4 min | Too many alarms, and nobody listens. |
|  | Lab and checkpoint | 12 min | Build a small dashboard from practice logs and write one alert. |
| **[4 The Weather Station](lesson-04-the-weather-station/README.md)** | Right in January, Wrong by June | 4 min | Watch a score slide over six months of practice data. |
|  | Measure the Shift | 5 min | Compare two charts, then use one number. |
|  | Retrain or Not? | 4 min | Drift is a sign to look, not an order to retrain. |
|  | Lab and checkpoint | 12 min | Find the month the data moved, then retrain and compare. |
| **[5 The Test Kitchen](lesson-05-the-test-kitchen/README.md)** | Taste Before You Serve | 4 min | Shadow, canary, and full release. |
|  | Set the Rules First | 4 min | What must be true to go from 5% to 25% to 100%. |
|  | Go Back Fast | 4 min | Move the label back, and watch the cost. |
|  | Lab and checkpoint | 13 min | Run a practice canary, apply your rules, and roll it back. |

## The promise, and what proves it

> By the end, you track every experiment, watch a live model, notice when the world changes, release a new version safely, and go back when you need to.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1 | Log every run, and pick one with a reason | All five runs are logged, and make check passes. |
| 2 | Register versions, and name the live one | You can name the live model's data and code in under a minute, and make check passes. |
| 3 | Build a dashboard and an alert people trust | The alert fires on the real problem and stays quiet on the rest. make check passes. |
| 4 | Find drift, and retrain only if it helps | You name the right month and the cause, and make my-check passes. |
| 5 | Release to a few first, and go back fast | The bad version never passes 5%, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 04, 11–15 · ARK Lesson 11
