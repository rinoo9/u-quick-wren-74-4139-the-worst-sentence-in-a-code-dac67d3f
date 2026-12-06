"""Worst sentence in a code review: the entry writer.

Writes one line — the single worst sentence a reviewer could drop on a
pull request — to the grader's output file.
"""

import os

REVIEW_LINE = "LGTM, but please rename the variable 'data' to something more descriptive, like 'data2'."


def entry_text():
    line = REVIEW_LINE.strip()
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert "\n" not in line, "entry must be a single line"
    return line


def main():
    line = entry_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
