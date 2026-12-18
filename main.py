#!/usr/bin/env python3
"""The Cold Email Subject Line Formula (u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Formula: Hey {name} — {specific number} {outcome} for {their role} at {peer company}. 12 minutes Thursday? Example: Hey Dana — 6 hours saved bookkeeping for two bakeries. 12 minutes Thursday?"
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
