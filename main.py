"""Typing Dots, Then Nothing: write one line to /output/entry.txt."""

import os

LINE = (
    "That typing bubble was a trailer for a cancelled movie: "
    "I reheated my tea twice, sat down, and the premiere was silence."
)


def main() -> None:
    # Gate: one line of 1-140 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 140, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
