"""Follow the trail from the live model back to its data and code."""
trail = [("label", "champion"), ("version", "2"), ("run", "try-3"), ("data", "a836d137de71"), ("code", "commit 7f3c2a1")]
print(" -> ".join(f"{name}: {value}" for name, value in trail))
