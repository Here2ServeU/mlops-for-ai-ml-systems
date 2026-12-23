"""A model trained in January, scored every month after."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from sklearn.metrics import f1_score
from sklearn.tree import DecisionTreeClassifier

from lab.months import load, numbers

months = load()
model = DecisionTreeClassifier(max_depth=3, class_weight="balanced", random_state=0).fit(*numbers(months["Jan"]))
for month, pets in list(months.items())[1:]:
    X, y = numbers(pets)
    score = f1_score(y, model.predict(X))
    print(f"{month}  F1 {score:.2f}  {'#' * round(score * 30)}")
