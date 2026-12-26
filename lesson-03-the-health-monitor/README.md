# Lesson 3: The Health Monitor

25 minutes · free and offline, on your own computer

> **Core idea:** Running is not the same as right.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What should never change once saved? *(A version.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A car's dashboard shows speed, fuel, and heat. You don't wait for smoke. But no light tells you that you are
driving to the wrong city.

**Your station:** the third one. You **watch the fridge**.

```text
write the recipe -> label the carton -> [WATCH THE FRIDGE] -> check the date -> let one table taste
```

**Three steps today:**

1. **Watch the service:** speed, errors, and traffic
2. **Watch the model:** inputs and answers
3. Alert only when a person must act

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Two Kinds of Healthy | 4 min |
| 2. The Four Numbers | 5 min |
| 3. Alerts People Trust | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. Two Kinds of Healthy (4 min)

Here are two parts of the same hour:

**Guess first:** which part of the hour is broken?

<!-- run -->
```bash
python lesson-03-the-health-monitor/demo/two_healthy.py
```

**You should see:**

```text
minutes 0 to 9: 100% of calls worked, and 20% of answers were yes
minutes 50 to 59: 98% of calls worked, and 100% of answers were yes
```

In the last ten minutes, nearly every call worked. A normal dashboard would be all green. But the model said **yes** to everyone.

| Healthy service | Healthy model |
|---|---|
| Is it up? Is it fast? | Are its answers still sensible? |
| You can tell right away | You often have to look for it |

You need to watch both.

## New words

| Word | Plain words |
|---|---|
| **Metric** | A number over time |
| **Log** | A written record of events |
| **Alert** | A message that needs action |

One more, for later in this lesson: **SLO**: the service level you aim for.

## 2. The Four Numbers (5 min)

Four numbers tell you most of what you need about a **service**:

**Guess first:** what happens to the slowest call when traffic doubles?

<!-- run -->
```bash
python lesson-03-the-health-monitor/demo/four_numbers.py
```

**You should see:**

```text
minute  traffic  errors  slowest   full
     5       20      0%    190 ms    53%
    40       20     60%   1962 ms    97%
```

| Number | The question |
|---|---|
| **Traffic** | How many calls? |
| **Errors** | How many failed? |
| **Speed** | How long do people wait? |
| **How full** | How close is it to its limit? |

Each one is a **metric**: a number over time. The lines in the log file are the written record behind them.

## 3. Alerts People Trust (4 min)

An alarm that goes off for burnt toast gets ignored on the day of the fire.

A good **alert** passes three tests:

1. **Something is really wrong,** and not just for one minute.
2. **A person can do something about it** right now.
3. **They know what to do first.** Write it in the alert.

An **SLO** is the level you aim for, like "99 of 100 calls work". Alert when you're about to miss it, not for every little bump.

---

## Break it, then fix it

This alarm is too nervous. It fires for one bad minute, over 4%:

<!-- run -->
```bash
python lesson-03-the-health-monitor/demo/alarm.py
```

**You should see:**

```text
8 alarms, at minutes: 1, 12, 18, 27, 38, 52, 55, 59
```

Only one of those is the real problem. The rest are noise.

1. Open `lesson-03-the-health-monitor/demo/alarm.py`. Change `LIMIT` to `0.2`, and keep `IN_A_ROW = 1`. Save, and run it. Better. But one-minute blips still get through.
2. Now change `IN_A_ROW` to `3`. Run it again.

**You should see:**

```text
1 alarms, at minutes: 40
```

3. Put `0.04, 1` back.

The price: you find out at minute 40, not 38. Two minutes, to earn an alarm that people trust.

## Lab (12 min)

**Your job:** Build a small dashboard from practice logs and write one alert.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-03-the-health-monitor/practice/health.py my-work/` | `Copy-Item lesson-03-the-health-monitor/practice/health.py my-work/` |

Open `my-work/health.py`, and fill the three gaps:

- [ ] **Gap 1:** the share of calls that failed.
- [ ] **Gap 2:** the share of good calls that answered yes.
- [ ] **Gap 3:** count the bad minutes in a row. One good minute sets it back to 0.

```bash
python my-work/health.py
```

**You should see:** a small dashboard. The left bars grow around minutes 38 to 45. The right bars fill up at the end. Under it, the
alert fired **once**, at minute 40.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 3` | `make my-check LESSON=3` |

**You should see:**

```text
Lesson 3 - The Health Monitor
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker also tries hours you haven't seen: some with blips, and one with two real problems.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| The alert never fires | The counter never gets past 1 | `bad` must keep growing: `bad + 1`, not `1` |
| It fires for one-minute blips | The counter never starts again | A good minute must set `bad` back to 0 |
| Every minute looks broken | You have it upside down | You have the share that worked. The errors are the rest |

## Self-check

1. The service is up. Is the model fine?
2. What makes a good alert?

<details><summary>Answers</summary>

1. You can't tell without checking its answers.
2. Someone can do something about it now.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Use the car. Which light on the dashboard makes you stop? Which one does everyone ignore?

## Your win

**You have a dashboard.** Next: notice when the world changes.

Go to **[Lesson 4: The Weather Station](../lesson-04-the-weather-station/README.md)**.

---

📚 Part of **MLOps for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
