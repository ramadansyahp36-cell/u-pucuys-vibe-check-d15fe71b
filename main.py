#!/usr/bin/env python3
"""Vibe Check — one funny, specific line naming the vibe this codebase gives off.

The whole codebase is this single file (plus a license and a README). The
program inspects its own repository, confirms the facts the line claims,
and writes the line to /output/entry.txt.

The line is deliberately self-referential: it is only true because this
repo really is one Python file that exists to write one sentence, dressed
up with the full ceremony of a license, a README, and a transcript bundle.
"""

import os
import sys

LINE = (
    "A single Python file whose whole codebase exists to write this one "
    "sentence, yet it still needed a license, a README, and a transcript "
    "bundle to do it."
)


def repo_root() -> str:
    """The directory this file lives in — the repository root."""
    return os.path.dirname(os.path.abspath(__file__))


def repo_facts(root: str) -> dict:
    """Count the Python files and check the ceremony files exist."""
    py_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames
            if not d.startswith(".") and d != "__pycache__"
        ]
        for name in filenames:
            if name.endswith(".py"):
                py_files.append(os.path.join(dirpath, name))
    return {
        "python_files": len(py_files),
        "has_license": os.path.isfile(os.path.join(root, "LICENSE")),
        "has_readme": os.path.isfile(os.path.join(root, "README.md")),
    }


def vibe_line(facts: dict) -> str:
    """The line, only when the repo really matches what it claims.

    If the facts ever change, say so plainly from the real counts instead
    of repeating a line that stopped being true.
    """
    if (
        facts["python_files"] == 1
        and facts["has_license"]
        and facts["has_readme"]
    ):
        return LINE
    return (
        "A Python codebase of %d file(s) that wrote this sentence "
        "about itself." % facts["python_files"]
    )


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    line = vibe_line(repo_facts(repo_root()))
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file is exactly the one sentence, 1-199 chars.
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
