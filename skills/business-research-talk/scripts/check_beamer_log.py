"""Check the final LaTeX pass of a rendered Beamer deck."""

import argparse
import re
import sys
from pathlib import Path

PROBLEMS = {
    "missing glyph": re.compile(r"Missing character:|Missing glyph:", re.I),
    "unresolved reference": re.compile(
        r"(?:LaTeX|Package (?:natbib|biblatex|hyperref)) Warning:.*"
        r"(?:undefined (?:references|citations)|(?:reference|citation).*undefined)", re.I),
    "LaTeX error": re.compile(r"^! |^.+:\d+: (?:LaTeX|Package .+) Error:|Fatal error occurred|Emergency stop"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    try:
        text = args.log.read_bytes().decode("utf-8", errors="replace")
    except OSError as exc:
        parser.error(str(exc))
    errors = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for problem, pattern in PROBLEMS.items():
            if pattern.search(line):
                errors.append(f"{args.log.name}:{line_number} {problem}")
    if not re.search(r"^Output written on .+?\s*\([1-9][0-9]* pages?[,)]", text, re.M | re.S):
        errors.append("No completed document recorded in this log.")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Final pass recorded output with no missing glyphs, unresolved references or TeX errors detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
