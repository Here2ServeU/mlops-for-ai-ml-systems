"""Two ways to go back. Which one would you want at 2 a.m.?"""
for way, steps in [("retrain the old model", ["find the data", "find the code", "train", "test", "release"]),
                   ("move the label", ["put 'champion' back on version 1"])]:
    print(f"{way}: {len(steps)} step{'s' if len(steps) > 1 else ''} ({', '.join(steps)})")
