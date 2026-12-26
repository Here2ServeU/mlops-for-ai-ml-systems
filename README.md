# MLOps for AI/ML Systems

**By the end, you track every experiment, watch a live model, notice when the world changes, release a new version safely, and go back when you need to.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up.

## Start here

You need no IT experience. Never opened a terminal? START-HERE shows you how.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-the-lab-notebook/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you track every experiment, watch a live model, notice when the world changes, release a new version safely, and go back when you need to.

## The one picture

**A model is like milk. It was good the day you bought it. Check the date.**

| With milk and soup | With a model | Lesson |
|---|---|:-:|
| Write down the recipe | Log every run | 1 |
| Label the carton | Register each version, and mark the one in use | 2 |
| Watch the fridge's temperature | Watch the service, and its answers | 3 |
| Check the date | Notice when the world changes | 4 |
| Let one table taste it first | Shadow, canary and rollback | 5 |

## The journey: 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [The Lab Notebook](lesson-01-the-lab-notebook/README.md) | *If you didn't write it down, it didn't happen.* | `five_runs.py` | 25 min |
| 2 | [The Model Shelf](lesson-02-the-model-shelf/README.md) | *One shelf, clear labels, one in use.* | `shelf.py` | 20 min |
| 3 | [The Health Monitor](lesson-03-the-health-monitor/README.md) | *Running is not the same as right.* | `health.py` | 25 min |
| 4 | [The Weather Station](lesson-04-the-weather-station/README.md) | *The model didn't change. The world did.* | `drift.py` | 25 min |
| 5 | [The Test Kitchen](lesson-05-the-test-kitchen/README.md) | *One table tastes it first.* | `canary.py` | 25 min |

**25 + 20 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course teaches the daily habits that keep one model healthy.

**Not yet:** feature stores, big pipeline tools, running MLflow for a whole company, and dashboards in Prometheus and Grafana.

## What you'll be able to do

- Log every run, and pick one with a reason
- Register versions, and name the live one
- Build a dashboard and an alert people trust
- Find drift, and retrain only if it helps
- Release to a few first, and go back fast

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py check` | `make check` | Does the course work on this computer? |
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Have you finished every lab? |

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
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Foundation |
| 5 | [Kubernetes for AI/ML Systems](https://github.com/Here2ServeU/kubernetes-for-ai-ml-systems) | Specialty |
| 6 | [LLMs for AI/ML Systems](https://github.com/Here2ServeU/llms-for-ai-ml-systems) | Specialty |
| 7 | [RAG for AI/ML Systems](https://github.com/Here2ServeU/rag-for-ai-ml-systems) | Specialty |
| 8 | [ML and GPUs for AI/ML Systems](https://github.com/Here2ServeU/ml-and-gpus-for-ai-ml-systems) | Specialty |
| **9** | **MLOps for AI/ML Systems** | **You are here** |
| 10 | [AI Agents for AI/ML Systems](https://github.com/Here2ServeU/ai-agents-for-ai-ml-systems) | Specialty |

It leads to **Zero to AI Ch 04, 11–15** and **ARK Lesson 11**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
