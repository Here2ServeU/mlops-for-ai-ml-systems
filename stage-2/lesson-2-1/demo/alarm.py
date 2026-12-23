"""Count the alarms. Change LIMIT and IN_A_ROW, and run it again."""
import csv

LIMIT, IN_A_ROW = 0.04, 1

rows = list(csv.DictReader(open("data/service_log.csv", encoding="utf-8")))
bad_minutes, alarms = 0, []
for minute in range(60):
    some = [row for row in rows if int(row["minute"]) == minute]
    errors = sum(row["status"] == "500" for row in some) / len(some)
    bad_minutes = bad_minutes + 1 if errors > LIMIT else 0
    if bad_minutes == IN_A_ROW:
        alarms.append(minute)
print(f"{len(alarms)} alarms, at minutes: {', '.join(map(str, alarms))}")
