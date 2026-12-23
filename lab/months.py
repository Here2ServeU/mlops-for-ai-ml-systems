"""Reads data/months.csv, one list of pets for each month."""
import csv

import numpy as np

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]


def load(path="data/months.csv"):
    with open(path, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    return {month: [row for row in rows if row["month"] == month] for month in MONTHS}


def numbers(pets):
    X = [[float(p["age_years"]), p["kind"] == "dog", p["kind"] == "cat", p["house_trained"] == "yes"] for p in pets]
    return np.array(X, dtype=float), np.array([int(p["adopted_soon"]) for p in pets])
