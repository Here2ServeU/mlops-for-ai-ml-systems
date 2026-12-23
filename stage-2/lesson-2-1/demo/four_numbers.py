"""Four numbers for two different minutes."""
import csv

rows = list(csv.DictReader(open("data/service_log.csv", encoding="utf-8")))
print("minute  traffic  errors  slowest   full")
for minute in ("5", "40"):
    some = [row for row in rows if row["minute"] == minute]
    errors = sum(row["status"] == "500" for row in some) / len(some)
    print(f"{minute:>6}  {len(some):7}  {errors:6.0%}  {max(int(r['ms']) for r in some):5} ms  {max(int(r['full']) for r in some):4}%")
