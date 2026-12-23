"""Ten tries, and no notes. Which settings made the best one?"""
import random

dice = random.Random(3)
scores = [round(0.40 + dice.random() * 0.1, 3) for _ in range(10)]
print("scores:", *scores)
print("best:", max(scores))
print("settings of the best one: ???")
