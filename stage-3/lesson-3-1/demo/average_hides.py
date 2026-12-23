"""The average looks fine. Look at each group."""
import json

table = json.load(open("data/releases.json", encoding="utf-8"))["new-soup"]["5"]
seen, old, new = (sum(group[key] for group in table.values()) for key in ("seen", "old_right", "new_right"))
print(f"{'everyone':9} old {old / seen:.0%}  new {new / seen:.0%}")
for name, group in table.items():
    print(f"{name:9} old {group['old_right'] / group['seen']:.0%}  new {group['new_right'] / group['seen']:.0%}")
