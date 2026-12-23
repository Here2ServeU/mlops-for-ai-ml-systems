"""The last ten minutes of the log. The service is fine. Look at the answers."""
import csv

rows = [row for row in csv.DictReader(open("data/service_log.csv", encoding="utf-8"))]
for name, start, end in [("minutes 0 to 9", 0, 10), ("minutes 50 to 59", 50, 60)]:
    some = [row for row in rows if start <= int(row["minute"]) < end]
    good = [row for row in some if row["status"] == "200"]
    yes = sum(row["answer"] == "yes" for row in good)
    print(f"{name}: {len(good) / len(some):.0%} of calls worked, and {yes / len(good):.0%} of answers were yes")
