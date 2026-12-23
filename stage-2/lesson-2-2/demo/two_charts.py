"""The ages in January and in April, side by side."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.months import load

months = load()
for name in ("Jan", "Apr"):
    ages = [int(pet["age_years"]) for pet in months[name]]
    print(name)
    for low, high in ((0, 3), (4, 7), (8, 11), (12, 15)):
        share = sum(low <= age <= high for age in ages) / len(ages)
        print(f"  {low:2} to {high:2}  {share:4.0%}  {'#' * round(share * 30)}")
