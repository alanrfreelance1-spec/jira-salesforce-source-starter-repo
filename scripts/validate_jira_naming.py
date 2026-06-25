#!/usr/bin/env python3
"""Validate that a branch name, commit title, or PR title includes a Jira key."""
import re
import sys

text = " ".join(sys.argv[1:]).strip()
if not text:
    print("Usage: validate_jira_naming.py '<branch or title text>'")
    sys.exit(2)

if not re.search(r"\b[A-Z]+-\d+\b", text):
    print("Missing Jira issue key. Expected format like DTB-715.")
    sys.exit(1)
print("Jira issue key found.")
