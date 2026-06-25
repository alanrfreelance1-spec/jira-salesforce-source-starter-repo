#!/usr/bin/env python3
"""Create a Jira-style branch name from issue key and summary."""
import re
import sys

if len(sys.argv) < 3:
    print("Usage: create_branch_from_jira.py DTB-715 'Ticket summary here'")
    sys.exit(2)
key = sys.argv[1].upper()
summary = " ".join(sys.argv[2:])
slug = re.sub(r"[^a-z0-9]+", "-", summary.lower()).strip("-")[:60].strip("-")
print(f"feature/{key}-{slug}")
