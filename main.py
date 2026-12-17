"""final_v2_REAL Was Temporary.

Writes the one-line excuse for a README that only says
"works on my machine" to /output/entry.txt, as the
program/v1 harness expects. The line is 190 characters,
inside the 280-character gate.
"""

import os

LINE = (
    "It works on my machine because my machine holds the only copy of the setup: "
    "47 undocumented env vars, hand-edited node_modules, and a database named "
    "final_v2_REAL that I swore was temporary."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE, "the excuse must stay on one line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run outside the grader sandbox: write beside this file.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
