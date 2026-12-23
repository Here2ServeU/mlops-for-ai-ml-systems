"""Out of 1,000 visitors, who gets an answer from the new model?"""
for name, share, seen in [("shadow", 1.00, 0), ("canary 5%", 0.05, 1), ("canary 25%", 0.25, 1), ("full", 1.00, 1)]:
    runs = round(1000 * share)
    print(f"{name:11} the new model answers {runs:4} calls, and {runs * seen:4} visitors see its answer")
