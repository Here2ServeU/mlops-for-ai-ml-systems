"""The test kitchen: a new model goes to 5% of visitors, then 25%, then everyone. The rules are set first."""
import json

STAGES = ["5", "25"]  # percent of visitors. After 25, a good model goes to 100
MAX_DROP = 0.03       # no group may lose more than 3 points
MIN_SEEN = 50         # fewer visitors than this is too few to judge


def passes(table):
    """True only if every group is safe."""
    for name, group in table.items():
        old, new = group["old_right"] / group["seen"], group["new_right"] / group["seen"]
        # Gap 1: stop if this group saw too few visitors.
        if group["seen"] < MIN_SEEN:
            return False
        # Gap 2: stop if the new model is worse than the old one by more than MAX_DROP.
        if new < old - MAX_DROP:
            print(f"    problem: {name} went from {old:.0%} to {new:.0%}")
            return False
    return True


def release(tables):
    """Version 1 is live, and version 2 wants its place. Return how far version 2 got, and who is live at the end."""
    shelf = {"champion": 1, "challenger": 2}
    for stage in STAGES:
        ok = passes(tables[stage])
        print(f"  {stage}%: {'pass' if ok else 'STOP'}")
        if not ok:
            # Nobody moves the label, so version 1 is still the champion.
            return {"reached": int(stage), "live": shelf["champion"]}
    # Gap 3: every stage passed. Move the "champion" label to the challenger's version.
    shelf["champion"] = shelf["challenger"]
    return {"reached": 100, "live": shelf["champion"]}


if __name__ == "__main__":
    results = {}
    for name, tables in json.load(open("data/releases.json", encoding="utf-8")).items():
        print(name)
        results[name] = release(tables)
        print(f"  reached {results[name]['reached']}%, live version: {results[name]['live']}")
    with open("my-work/release.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)
