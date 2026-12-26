"""Typing Dots, Then Nothing: write one line to /output/entry.txt."""

import os

LINE = (
    "He typed for ages, then nothing - I reheated my tea twice "
    "waiting for a message that never came."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
