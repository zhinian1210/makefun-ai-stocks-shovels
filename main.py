"""One-line call on AI stocks vs Bitcoin, one year out.

Writes exactly one sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output).
"""

import os

LINE = (
    "AI stocks will sell the shovels, Bitcoin will argue about the gold, "
    "and both will charge rent in volatility."
)


MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
