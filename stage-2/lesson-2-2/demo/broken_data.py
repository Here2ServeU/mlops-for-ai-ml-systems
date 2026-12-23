"""Retrain on broken data. Someone swapped the yes and no answers. Does the gate stop it?"""
import sys; sys.path.insert(0, ".")  # find the lab folder

from sklearn.metrics import f1_score
from sklearn.tree import DecisionTreeClassifier

from lab.months import load, numbers

BROKEN = True
months = load()
X_june, y_june = numbers(months["Jun"])


def score(pets, broken=False):
    X, y = numbers(pets)
    model = DecisionTreeClassifier(max_depth=3, class_weight="balanced", random_state=0).fit(X, 1 - y if broken else y)
    return f1_score(y_june, model.predict(X_june))


old, new = score(months["Jan"]), score(months["Apr"] + months["May"], BROKEN)
print(f"old model: F1 {old:.2f}")
print(f"new model: F1 {new:.2f}")
print("gate:", "ship the new one" if new > old else "STOP. Keep the old one")
