"""Find the month the data moved, and why. Then retrain, and ship only if it helps."""
import json
import math
import sys; sys.path.insert(0, ".")  # find the lab folder

from sklearn.metrics import f1_score
from sklearn.tree import DecisionTreeClassifier

from lab.months import MONTHS, load, numbers

LIMIT = 0.2  # a common rule of thumb: above 0.2, take a look
COLUMNS = ["age_years", "kind", "house_trained"]


def shares(pets, column):
    """The share of pets in each group. Ages go in groups of 4 years."""
    groups = [str(int(pet[column]) // 4) if column == "age_years" else pet[column] for pet in pets]
    return {group: groups.count(group) / len(groups) for group in set(groups)}


def shift(before, now, column):
    """One number for how far a column moved. 0 means it didn't. It's called PSI."""
    old, new = shares(before, column), shares(now, column)
    total = 0
    for group in old.keys() | new.keys():
        a, b = old.get(group, 0.001), new.get(group, 0.001)
        total += (b - a) * math.log(b / a)
    return total


def find_drift(months):
    """Return (month, column) for the first big shift since January, or (None, None)."""
    for month in MONTHS[1:]:
        # Gap 1: how far did each column move, from January to this month?
        moved = {column: shift(months["Jan"], months[month], column) for column in COLUMNS}
        # Gap 2: which column moved the most?
        top = max(moved, key=moved.get)
        if moved[top] > LIMIT:
            return month, top
    return None, None


def score(study, check):
    X, y = numbers(study)
    X_check, y_check = numbers(check)
    model = DecisionTreeClassifier(max_depth=3, class_weight="balanced", random_state=0).fit(X, y)
    return round(float(f1_score(y_check, model.predict(X_check))), 3)


def gate(old, new):
    """Gap 3: ship the new model only if it is better than the old one."""
    return new > old


if __name__ == "__main__":
    months = load()
    month, cause = find_drift(months)
    print(f"the data moved in {month}. The column that moved most: {cause}")
    old = score(months["Jan"], months["Jun"])
    new = score(months["Apr"] + months["May"], months["Jun"])
    ship = gate(old, new)
    print(f"on June pets: old model F1 {old}, retrained model F1 {new}")
    print("ship the new one" if ship else "keep the old one")
    with open("my-work/drift.json", "w", encoding="utf-8") as file:
        json.dump({"month": month, "cause": cause, "old": old, "new": new, "ship": bool(ship)}, file, indent=2)
