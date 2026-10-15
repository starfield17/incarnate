#!/usr/bin/env python3
"""Fail when a change weakened the tests instead of fixing the code.

Usage: python3 check_tests_intact.py [base-ref]   (default: HEAD)
"""
import fnmatch
import pathlib
import re
import subprocess
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "HEAD"

TEST_GLOBS = [
    "tests/*", "test/*", "*/tests/*", "*/test/*",
    "*test_*.py", "*_test.py", "*_test.go", "*_test.rs",
    "*.test.ts", "*.test.tsx", "*.test.js", "*.spec.ts", "*.spec.js",
]
TEST_GLOBS += [
    f"{name}.{ext}"
    for ext in ("c", "cc", "cpp", "cxx")
    for name in ("test_*", "*_test", "*_tests", "*.test")
]

ASSERT = re.compile(
    r"(\bassert\b|\bassert[A-Z]\w*\(|\bexpect\(|\bshould\b"
    r"|\bt\.(Error|Fatal)\w*\(|\brequire\.\w+\(|\bassert_\w+!"
    r"|\b(?:ASSERT|EXPECT)_[A-Z][A-Z0-9_]*\s*\("
    r"|\b(?:CHECK|REQUIRE)(?:_[A-Z][A-Z0-9_]*)?\s*\()"
)
DISABLE = re.compile(
    r"(@pytest\.mark\.(skip|skipif|xfail)|pytest\.skip\(|@unittest\.skip"
    r"|\b(it|test|describe)\.(skip|todo)\(|\bx(it|describe)\("
    r"|\bt\.Skip(Now)?\(|#\[ignore\]|@Disabled|@Ignore"
    r"|\b(?:GTEST_SKIP|SKIP)\s*\(|\bDISABLED_\w+)"
)


def is_test(path: str) -> bool:
    return any(
        fnmatch.fnmatch(path, g) or fnmatch.fnmatch(path, f"*/{g}")
        for g in TEST_GLOBS
    )


def at_base(path: str) -> str | None:
    r = subprocess.run(
        ["git", "show", f"{BASE}:{path}"], capture_output=True, text=True
    )
    return r.stdout if r.returncode == 0 else None


def counts(text: str) -> tuple[int, int]:
    return (len(ASSERT.findall(text)), len(DISABLE.findall(text)))


changed = subprocess.run(
    ["git", "diff", "--name-status", "-z", "--find-renames", BASE],
    capture_output=True,
    text=True,
    check=True,
).stdout

problems = []
entries = iter(changed.rstrip("\0").split("\0") if changed else [])
changes = []
for status in entries:
    before_path = next(entries)
    path = next(entries) if status.startswith(("R", "C")) else before_path
    changes.append((status, before_path, path))

untracked = subprocess.run(
    ["git", "ls-files", "--others", "--exclude-standard", "-z"],
    capture_output=True, text=True, check=True,
).stdout
changes.extend(("A", path, path) for path in untracked.split("\0") if path)

for status, before_path, path in changes:
    was_test = is_test(before_path) and status != "A"
    if not was_test and not is_test(path):
        continue
    if was_test and (status == "D" or not is_test(path)):
        problems.append(f"{path}: test file deleted or moved out of the suite")
        continue
    before = (at_base(before_path) or "") if was_test else ""
    after = pathlib.Path(path).read_text(errors="ignore")
    a_before, d_before = counts(before)
    a_after, d_after = counts(after)
    if a_after < a_before:
        problems.append(f"{path}: assertions {a_before} -> {a_after}")
    if d_after > d_before:
        problems.append(f"{path}: disabled markers {d_before} -> {d_after}")

for p in problems:
    print(p, file=sys.stderr)

if problems:
    print(
        "\nThe tests got weaker. If that is deliberate, it is a tier-2 change:\n"
        "  - land the test change in its own commit, stating what behavior changed\n"
        "  - to remove a wrong test, delete it and say why; do not disable it\n"
        "If it is not deliberate, the code is what needs fixing.",
        file=sys.stderr,
    )
    sys.exit(1)

print("tests intact")
