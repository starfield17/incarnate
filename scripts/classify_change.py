#!/usr/bin/env python3
"""Print the tier of the current change.

Usage: python3 classify_change.py [base-ref] [config-path]
  base-ref default: HEAD
  config-path default: tools/tiers.txt
Exit codes: 0 (tier 0 or tier 1), 2 (tier 2), 3 (tier 3), 4 (tier 4).
"""
import fnmatch
import pathlib
import subprocess
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
CFG = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "tools/tiers.txt")

if not CFG.is_file():
    print(f"classify_change: missing config {CFG}", file=sys.stderr)
    sys.exit(2)

rules = []
module_roots = []
for line in CFG.read_text().splitlines():
    line = line.split("#", 1)[0].strip()
    if not line:
        continue
    kind, _, value = line.partition(" ")
    value = value.strip().rstrip("/")
    if kind == "module-root":
        module_roots.append(value)
    else:
        rules.append((kind, value))


def run(*args: str, nul: bool = False) -> list[str]:
    output = subprocess.run(
        list(args), capture_output=True, text=True, check=True
    ).stdout
    return output.rstrip("\0").split("\0") if nul and output else output.splitlines()


changed_status = iter(run("git", "diff", "--name-status", "-z", "--find-renames", BASE, nul=True))
changed = []
for status in changed_status:
    changed.append(next(changed_status))
    if status.startswith(("R", "C")):
        changed.append(next(changed_status))
changed += run("git", "ls-files", "--others", "--exclude-standard", "-z", nul=True)


def kinds(path: str) -> set[str]:
    out = set()
    for kind, glob in rules:
        if fnmatch.fnmatch(path, glob) or fnmatch.fnmatch(path, f"*/{glob}"):
            out.add(kind)
    return out


def first_level_modules(paths: list[str], root: str) -> set[str]:
    prefix = root + "/"
    out = set()
    for path in paths:
        if path.startswith(prefix):
            rest = path[len(prefix):]
            if "/" in rest:
                out.add(rest.split("/", 1)[0])
    return out


structure_events = []
base_files = run("git", "ls-tree", "-r", "--name-only", "-z", BASE, nul=True)
current_files = [
    path
    for path in run("git", "ls-files", "--cached", "--others", "--exclude-standard", "-z", nul=True)
    if pathlib.Path(path).exists()
]
for root in module_roots:
    before = first_level_modules(base_files, root)
    after = first_level_modules(current_files, root)
    for name in sorted(after - before):
        structure_events.append(f"new module: {root}/{name}")
    for name in sorted(before - after):
        structure_events.append(f"deleted module: {root}/{name}")

hits = {"structure": [], "contract": [], "test": [], "internal": []}
for path in sorted(set(changed)):
    for kind in kinds(path) or {"internal"}:
        hits.setdefault(kind, []).append(path)

if not changed and not structure_events:
    print("tier 0 — nothing changed")
    sys.exit(0)

if structure_events or hits["structure"]:
    print("tier 4 — STRUCTURE. Run Skeleton before continuing, then return to Metabolism.")
    for event in structure_events:
        print(f"  {event}")
    for path in hits["structure"]:
        print(f"  architecture policy: {path}")
    sys.exit(4)

for kind, tier, verdict in [
    (
        "contract",
        3,
        "STOP. A public/deployment contract changed. Name the callers and impact; seek a human decision if the break was not already authorized.",
    ),
    (
        "test",
        2,
        "Tests changed. They land in their own commit, before the implementation.",
    ),
]:
    if hits[kind]:
        print(f"tier {tier} — {verdict}")
        for p in hits[kind]:
            print(f"  {p}")
        sys.exit(tier)

print(f"tier 1 — internal only ({len(hits['internal'])} file(s)). Existing tests are the gate.")
sys.exit(0)
