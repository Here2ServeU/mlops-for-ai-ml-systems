# Lesson 5: The Test Kitchen

25 minutes · free and offline, on your own computer

> **Core idea:** One table tastes it first.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Drift is high but the score is steady. Retrain? *(Not always. Look into it first.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A chef has a new soup. She doesn't serve the whole room. She gives it to one table, watches their faces, and
then decides.

**Your station:** the fifth one. You **let one table taste it first**.

```text
write the recipe -> label the carton -> watch the fridge -> check the date -> [LET ONE TABLE TASTE]
```

**Three steps today:**

1. **Shadow:** run it beside the old one, unseen
2. **Canary:** a few real users first
3. Promote or roll back

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Taste Before You Serve | 4 min |
| 2. Set the Rules First | 4 min |
| 3. Go Back Fast | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. Taste Before You Serve (4 min)

The new model did well in your tests. Real visitors are different. So let it into the kitchen slowly.

**Guess first:** in which way do no visitors see the new answers?

<!-- run -->
```bash
python lesson-05-the-test-kitchen/demo/three_ways.py
```

**You should see:**

```text
shadow      the new model answers 1000 calls, and    0 visitors see its answer
canary 5%   the new model answers   50 calls, and   50 visitors see its answer
canary 25%  the new model answers  250 calls, and  250 visitors see its answer
full        the new model answers 1000 calls, and 1000 visitors see its answer
```

| Step | Like | What you learn |
|---|---|---|
| **Shadow** | The chef tastes it alone | Does it work on real calls? Nobody sees its answers |
| **Canary** | One table tastes it | Do real people do well with it? |
| **Full** | The whole room | It's the new champion |

The live model is the **champion**. The new one is the **challenger**. It has to earn the place.

## New words

| Word | Plain words |
|---|---|
| **Shadow** | A new model that answers but is not used |
| **Canary** | A release to a few users |
| **Rollback** | Going back to the last good version |

One more, for later in this lesson: **Champion and challenger**: the live model and the one trying to replace it.

## 2. Set the Rules First (4 min)

Write the rules **before** the release. After, you'll want it to pass, and hope will move the bar.

Ours are:

- Go from 5% to 25% to 100%.
- **No group** may lose more than 3 points.
- Each group needs at least 50 visitors. Fewer than that is luck.

Why "no group", and not "on average"?

**Guess first:** the average went up. Did every group gain?

<!-- run -->
```bash
python lesson-05-the-test-kitchen/demo/average_hides.py
```

**You should see:**

```text
everyone  old 89%  new 90%
dog       old 90%  new 95%
cat       old 88%  new 93%
rabbit    old 90%  new 40%
```

Everyone together: about the same. Rabbits: a disaster. There are fewer rabbits, so the average hides them. **Always look at each
group.**

## 3. Go Back Fast (4 min)

Things will go wrong. What matters is how fast you get back.

**Guess first:** which is faster, retraining or moving a label?

<!-- run -->
```bash
python lesson-05-the-test-kitchen/demo/go_back.py
```

**You should see:**

```text
retrain the old model: 5 steps (find the data, find the code, train, test, release)
move the label: 1 step (put 'champion' back on version 1)
```

This is why you kept the old version on the shelf. A **rollback** is moving one label.

Watch the cost too. While two models run side by side, you pay for both. Decide now how long the old one stays up.

---

## Break it, then fix it

The new soup fails for one group. You'll catch it in the lab, at 5%. First, see what happens without the group rule:

1. Finish the lab. Then open `my-work/canary.py`, and change `MAX_DROP = 0.03` to `MAX_DROP = 0.60`. Save, and run it.
2. The new soup sails through to 100%. Six out of ten rabbits now get a wrong answer.
3. Put `0.03` back, and run it again. It stops at 5%.

At 5%, a bad model reached 50 rabbits. At 100%, it would have been all of them.

## Lab (13 min)

**Your job:** Run a practice canary, apply your rules, and roll it back.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-05-the-test-kitchen/practice/canary.py my-work/` | `Copy-Item lesson-05-the-test-kitchen/practice/canary.py my-work/` |

Open `my-work/canary.py`, and fill the three gaps:

- [ ] **Gap 1:** too few visitors to judge.
- [ ] **Gap 2:** this group lost too much.
- [ ] **Gap 3:** move the label.

```bash
python my-work/canary.py
```

**You should see:** `new-soup` stops at 5%, and version 1 stays live. `better-soup` passes 5% and 25%, and version 2 is live.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 5` | `make my-check LESSON=5` |

**You should see:**

```text
Lesson 5 - The Test Kitchen
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker also tries a release that fails late, at 25%, and one with too few visitors.

Then run the finish line for the whole course:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

Every line should say `[OK]`.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| Both soups stop at 5% | Your rule is too strict | A group may lose a little. Compare with `old - MAX_DROP` |
| Both soups reach 100% | Your rule never says stop | Check which way your `<` points |
| Version 1 is live after a good release | The label didn't move | Gap 3 should read the challenger's number from `shelf` |

## Self-check

1. Why set the rules before the release?
2. What makes a rollback fast?

<details><summary>Answers</summary>

1. So hope doesn't change the bar.
2. The old version is still on the shelf.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Pick a change at home, like a new dinner rule. How would you try it on one night first? What would make you stop?

## Your win

**You can release without fear.** Next: AI Agents for AI/ML Systems.

Bring your own project to the **[capstone](../docs/CAPSTONE.md)**.

---

📚 Part of **MLOps for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
