#!/usr/bin/env python3
"""Fail if a module imports something its policy does not allow.

Usage: python3 check_boundaries.py [config-path]   (default: tools/boundaries.yaml)
"""
import pathlib
import re
import sys
import yaml

CFG_PATH = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "tools/boundaries.yaml")
if not CFG_PATH.is_file():
    print(f"boundary check setup failure: missing config {CFG_PATH}", file=sys.stderr)
    sys.exit(2)

CFG = yaml.safe_load(CFG_PATH.read_text()) or {}
ROOT = pathlib.Path(CFG.get("root", ""))
MODULES = CFG.get("modules", {})
INTERNAL = CFG.get("internal_dir", "internal")

if not ROOT.is_dir() or not MODULES:
    print(f"boundary check setup failure: invalid root '{ROOT}' or empty modules in {CFG_PATH}", file=sys.stderr)
    sys.exit(2)

# Widen this for other languages; the shape of an import line is all we need.
IMPORT = re.compile(
    r"""^\s*(?:from|import|use|require\(|#include\s*["<])\s*["'<]?([\w./:-]+)""",
    re.MULTILINE,
)
SUFFIXES = {".py", ".ts", ".tsx", ".js", ".go", ".rs", ".java", ".kt"}


def module_of(path: pathlib.Path) -> str | None:
    parts = path.relative_to(ROOT).parts
    return parts[1] if len(parts) > 1 and parts[0] == "modules" else None


scanned = 0
violations = []
for f in ROOT.rglob("*"):
    if f.suffix not in SUFFIXES or not f.is_file():
        continue
    owner = module_of(f)
    if owner is None:
        continue
    scanned += 1
    allowed = set(MODULES.get(owner, {}).get("may_depend_on", [])) | {owner}
    for target in IMPORT.findall(f.read_text(errors="ignore")):
        norm = target.replace(".", "/")
        for other in MODULES:
            if other == owner or f"modules/{other}" not in norm:
                continue
            if other not in allowed:
                AllowList = ", ".join(sorted(MODULES.get(owner, {}).get("may_depend_on", []))) or "none"
                violations.append(
                    f"{f}: {owner} -> {other} (not allowed)\n"
                    f"  {owner} may depend on: {AllowList}\n"
                    f"  If this dependency is real, update {CFG_PATH} in its own commit and say why."
                )
            elif f"/{INTERNAL}/" in norm:
                violations.append(
                    f"{f}: {owner} -> {other} internals (import through {other}'s public surface)"
                )

if scanned == 0:
    print(f"boundary check setup failure: 0 owned files discovered under {ROOT}/modules", file=sys.stderr)
    sys.exit(2)

for v in sorted(set(violations)):
    print(v, file=sys.stderr)
print(f"{len(set(violations))} boundary violation(s) across {scanned} file(s)", file=sys.stderr)
sys.exit(1 if violations else 0)
