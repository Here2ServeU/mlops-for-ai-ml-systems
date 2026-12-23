# MLOps for AI/ML Systems

**By the end, you track every experiment, watch a live model, notice when the world changes, release a new version safely, and go back when you need to.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course and build your box.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The one picture

**A model is like milk. It was good the day you bought it. Check the date.**

| With milk and soup | With a model | Lesson |
|---|---|:-:|
| Write down the recipe | Log every run | 1.1 |
| Label the carton | Register each version, and mark the one in use | 1.2 |
| Watch the fridge's temperature | Watch the service, and its answers | 2.1 |
| Check the date | Notice when the world changes | 2.2 |
| Let one table taste it first | Shadow, canary and rollback | 3.1 |

## The journey: 3 stages, 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: Know What You Shipped** | | | **45 min** |
| 1.1 | [The Lab Notebook](stage-1/lesson-1-1/README.md) | *If you didn't write it down, it didn't happen.* | `five_runs.py` | 25 min |
| 1.2 | [The Model Shelf](stage-1/lesson-1-2/README.md) | *One shelf, clear labels, one in use.* | `shelf.py` | 20 min |
| | **Stage 2: Watch It Work** | | | **50 min** |
| 2.1 | [The Health Monitor](stage-2/lesson-2-1/README.md) | *Running is not the same as right.* | `health.py` | 25 min |
| 2.2 | [The Weather Station](stage-2/lesson-2-2/README.md) | *The model didn't change. The world did.* | `drift.py` | 25 min |
| | **Stage 3: Release Safely & make ready** | | | **25 min** |
| 3.1 | [The Test Kitchen](stage-3/lesson-3-1/README.md) | *One table tastes it first.* | `canary.py` | 25 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Have you finished every lab? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**What's real, and what's practice.** You use the real MLflow, on your own laptop, with no account. The models are real and tiny.
The service log, the six months of data and the release numbers are made up, so you can meet a bad day safely.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 9 of 12**. It's the fifth specialty. Take Python and DevOps for AI/ML Systems first. Take this one before AI Agents.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | Cloud for AI/ML Systems | Foundation |
| 5 | Kubernetes for AI/ML Systems | Specialty |
| 6 | LLMs for AI/ML Systems | Specialty |
| 7 | RAG for AI/ML Systems | Specialty |
| 8 | ML and GPUs for AI/ML Systems | Specialty |
| **9** | **MLOps for AI/ML Systems** | **You are here** |
| 10 | AI Agents for AI/ML Systems | Specialty |

It leads to **Zero to AI Ch 04, 11–15** and **ARK Lesson 11**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
