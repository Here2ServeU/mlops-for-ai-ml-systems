"""Makes the practice logs and months. You don't need to run it. Same seed, same files."""
import csv
import random


def write(name, rows):
    with open(f"data/{name}", "w", encoding="utf-8", newline="") as file:
        sheet = csv.DictWriter(file, rows[0].keys(), lineterminator="\n")
        sheet.writeheader()
        sheet.writerows(rows)


def service_log(name, seed, trouble, blips):
    """One hour of calls. Errors rise during the trouble minutes. A blip is one bad minute that fixes itself."""
    dice, rows = random.Random(seed), []
    for minute in range(60):
        chance = 0.45 if minute in trouble else 0.5 if minute in blips else 0.01
        for _ in range(20):
            bad = dice.random() < chance
            rows.append({"minute": minute, "status": 500 if bad else 200, "ms": dice.randint(900, 2000) if bad else dice.randint(80, 200),
                         "full": dice.randint(85, 97) if minute in trouble else dice.randint(30, 55),
                         "answer": "" if bad else "yes" if minute >= 50 or dice.random() < 0.25 else "no"})
    write(name, rows)


def months():
    """From April on, a partner shelter sends older pets, and a new program helps them find homes fast."""
    dice, rows = random.Random(7), []
    for month in ("Jan", "Feb", "Mar", "Apr", "May", "Jun"):
        for _ in range(200):
            late = month in ("Apr", "May", "Jun")
            age = dice.randint(7, 15) if late and dice.random() < 0.55 else dice.randint(0, 6)
            kind, trained = dice.choice(["dog", "cat", "rabbit"]), dice.choice(["yes", "no"])
            chance = 0.85 if age <= 1 else 0.8 if age >= 7 and late else 0.12
            rows.append({"month": month, "age_years": age, "kind": kind, "house_trained": trained, "adopted_soon": int(dice.random() < chance)})
    write("months.csv", rows)


service_log("service_log.csv", 1, trouble=range(38, 46), blips=(12, 27))
months()
