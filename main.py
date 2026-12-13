#!/usr/bin/env python3
"""One-line excuse entry: a 400-line config file to print hello world.

The program writes exactly one line to /output/entry.txt for the judge.
Pure Python standard library only; no input, no network, deterministic.
"""

import os
import sys

LINE = (
    "I heard 'hello world' as a summoning, so 399 config lines draw "
    "the salt circle — and I won't delete one in case whatever "
    "answered notices."
)

MAX_CHARS = 300


def validate(line):
    """Return a list of problems with the entry line (empty means valid)."""
    problems = []
    if not isinstance(line, str):
        return ["line is not text"]
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line is not a single line")
    if len(line) > MAX_CHARS:
        problems.append("line is longer than 300 characters")
    lowered = line.lower()
    for needed in ("hello world", "config"):
        if needed not in lowered:
            problems.append("line never mentions " + needed)
    if "399" not in line and "400" not in line:
        problems.append("line never mentions the 400-line config")
    return problems


def output_path():
    """Grader path when /output exists, else a local output folder."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_entry():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


def self_check():
    cases = [
        (LINE, True),
        ("", False),
        ("   ", False),
        ("two\nlines about hello world config 400", False),
        ("x" * 301, False),
        ("a config file with 400 lines but no greeting", False),
        ("hello world with no file mentioned, 400 of them", False),
        ("hello world config, no numbers at all", False),
    ]
    failures = 0
    for text, should_pass in cases:
        passed = not validate(text)
        if passed != should_pass:
            failures += 1
            print("FAIL case should_pass=%s text=%r" % (should_pass, text[:40]))
    if failures:
        print("self-check: %d failure(s)" % failures)
        return 1
    print("self-check OK: %d cases, line is %d chars" % (len(cases), len(LINE)))
    return 0


def main(argv):
    if argv == ["--check"]:
        return self_check()
    if argv:
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
