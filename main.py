"""AI Coworker One-Liner Sprint entry.

Writes a single humorous line about working with an AI coworker
to entry.txt in the grader output directory.
"""

import os

# The whole entry: one line, well under the 120-character cap.
LINE = "My AI coworker left the typing dots on for six hours, then replied 'k'."


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} out of range"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
