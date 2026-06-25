#!/usr/bin/env python3
"""Summarize Salesforce metadata inventory CSV."""
import csv
from collections import Counter
from pathlib import Path

path = Path("data/Salesforce_Metadata_Component_Inventory.csv")
counts = Counter()
with path.open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        counts[row["Suggested Repository"]] += 1
for repo, count in sorted(counts.items()):
    print(f"{repo}: {count}")
