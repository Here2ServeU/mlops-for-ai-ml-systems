"""Two runs, two different tests. Set SAME_TEST to True, and run it again."""
SAME_TEST = False
hard_test, easy_test = [1, 1, 1, 0, 0, 1, 0, 1], [1, 1, 1, 1, 1, 1, 1, 0]  # 1 means the model got it right


def score(name, answers):
    print(f"{name}: {sum(answers)} of {len(answers)} right")


score("run A, on the hard test", hard_test)
score("run B, on the hard test", [1, 0, 1, 0, 0, 1, 0, 0]) if SAME_TEST else score("run B, on the easy test", easy_test)
