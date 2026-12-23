"""Reads the pet data, and splits it the same way every time."""
import csv
import hashlib

import numpy as np

DATA = "data/pets.csv"


def fingerprint(path=DATA):
    """A short code for a file. Change one letter in the file, and the code changes."""
    with open(path, "rb") as file:
        return hashlib.sha256(file.read()).hexdigest()[:12]


def load(path=DATA):
    with open(path, encoding="utf-8") as file:
        pets = [pet for pet in csv.DictReader(file) if pet["age_years"]]
    X = np.array([[float(p["age_years"]), p["kind"] == "dog", p["kind"] == "cat", p["size"] == "small", p["size"] == "large",
                   p["house_trained"] == "yes"] for p in pets], dtype=float)
    return X, np.array([int(p["adopted_soon"]) for p in pets])


def split(X, y, seed=42):
    """Shuffle, then keep 1 pet in 5 hidden for the check."""
    order = np.random.default_rng(seed).permutation(len(y))
    cut = len(y) // 5
    return X[order[cut:]], y[order[cut:]], X[order[:cut]], y[order[:cut]]
