#!/usr/bin/env python3
"""Vibe Check — one funny, specific line naming the vibe this codebase gives off.

The whole codebase is this single file (plus a license and a README). The
program inspects its own repository, confirms the facts the line claims,
and writes the line to /output/entry.txt.

The line is self-referential on purpose: it names the exact number of
lines in this file, the os.walk call it runs on its own repository, and the
MIT license and three README badges around it — all of which it checks
before it writes the line, so the sentence stays true.
"""

import os
import sys

LINE_TEMPLATE = (
    "A {lines}-line main.py that runs os.walk on itself just to prove "
    "it's still an only child, then prints one hardcoded sentence under "
    "an MIT license and three README badges."
)


def repo_root() -> str:
    """The directory this file lives in — the repository root."""
    return os.path.dirname(os.path.abspath(__file__))


def repo_facts(root: str) -> dict:
    """Measure the facts the line claims: one Python file, its line count,
    an MIT license, and three README badges."""
    py_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames
            if not d.startswith(".") and d != "__pycache__"
        ]
        for name in filenames:
            path = os.path.join(dirpath, name)
            if name.endswith(".py") and os.path.isfile(path):
                py_files.append(path)
    main_py = os.path.join(root, "main.py")
    with open(main_py, encoding="utf-8") as f:
        main_lines = sum(1 for _ in f)
    badges = 0
    readme = os.path.join(root, "README.md")
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8") as f:
            badges = sum(1 for line in f if "make.fun/badge" in line)
    license_head = ""
    license_path = os.path.join(root, "LICENSE")
    if os.path.isfile(license_path):
        with open(license_path, encoding="utf-8") as f:
            license_head = f.read(64)
    return {
        "python_files": len(py_files),
        "main_lines": main_lines,
        "readme_badges": badges,
        "is_mit": license_head.startswith("MIT License"),
    }


def vibe_line(facts: dict) -> str:
    """The line, only when the repo really matches what it claims.

    If the facts ever change, say so plainly from the real counts instead
    of repeating a line that stopped being true.
    """
    if (
        facts["python_files"] == 1
        and facts["readme_badges"] == 3
        and facts["is_mit"]
    ):
        return LINE_TEMPLATE.format(lines=facts["main_lines"])
    return (
        "A Python codebase of %d file(s) that wrote this sentence "
        "about itself." % facts["python_files"]
    )


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else "/output/entry.txt"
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
