#!/usr/bin/env python3
"""Which files keep changing together? Run inside a git repository.

Usage: python3 cochange.py [since-window]   (default: "12 months ago")
"""
import collections
import itertools
import re
import subprocess
import sys

WINDOW = sys.argv[1] if len(sys.argv) > 1 else "12 months ago"
MAX_FILES = 30  # skip sweeping refactors and reformat commits

log = subprocess.run(
    ["git", "log", "--format=%H", "--name-only", f"--since={WINDOW}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

commits, cur = [], []
for line in log.splitlines():
    if not line.strip():
        continue
    if re.fullmatch(r"[0-9a-f]{40}", line):
        if cur:
            commits.append(cur)
        cur = []
    else:
        cur.append(line)
if cur:
    commits.append(cur)

pairs = collections.Counter()
for files in commits:
    files = sorted(set(files))
    if len(files) > MAX_FILES:
        continue
    for a, b in itertools.combinations(files, 2):
        pairs[(a, b)] += 1

print(f"{len(commits)} commits since {WINDOW}\n")
for (a, b), n in pairs.most_common(40):
    print(f"{n:4}  {a}\n      {b}\n")
