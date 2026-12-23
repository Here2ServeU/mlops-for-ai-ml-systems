"""A small dashboard from the practice log, and one alert that people can trust."""
import csv
import json


def read_log(path="data/service_log.csv"):
    with open(path, encoding="utf-8") as file:
        return list(csv.DictReader(file))


def by_minute(rows):
    """Turn single calls into one line for each minute."""
    lines = []
    for minute in sorted({int(row["minute"]) for row in rows}):
        calls = [row for row in rows if int(row["minute"]) == minute]
        good = [row for row in calls if row["status"] == "200"]
        lines.append({
            "minute": minute,
            "traffic": len(calls),
            # Gap 1: the share of calls that failed. Calls that aren't good are bad.
            "errors": 1 - len(good) / len(calls),
            "slowest_ms": max(int(row["ms"]) for row in calls),
            "full": max(int(row["full"]) for row in calls),
            # Gap 2: watch the model too. What share of the good calls answered "yes"?
            "yes": sum(row["answer"] == "yes" for row in good) / len(good) if good else 0.0,
        })
    return lines


def alert(lines, limit=0.2, in_a_row=3):
    """Return the minutes when the alert fires. It fires once for each problem, after a few bad minutes in a row."""
    fired, bad = [], 0
    for line in lines:
        # Gap 3: one more bad minute if the errors are over the limit. If not, go back to 0.
        bad = bad + 1 if line["errors"] > limit else 0
        if bad == in_a_row:
            fired.append(line["minute"])
    return fired


if __name__ == "__main__":
    lines = by_minute(read_log())
    fired = alert(lines)
    print("minute  errors                      yes answers")
    for line in lines[::3]:
        print(f"{line['minute']:>6}  {'#' * round(line['errors'] * 20):20}  {'*' * round(line['yes'] * 20)}")
    with open("my-work/health.json", "w", encoding="utf-8") as file:
        json.dump({"fired": fired, "lines": lines}, file, indent=2)
    print("the alert fired at minute:", *fired)
