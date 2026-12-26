"""Typing Dots, Then Nothing: write one line to /output/entry.txt."""

import os

LINE = (
    "Those three dots were a trailer for a cancelled movie: "
    "I reheated my tea twice, sat down, and the premiere was silence."
)


def main() -> None:
    # Gate: one line of 1-140 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 140, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write to a fresh temp file, then atomically replace, so the grader
    # never sees a half-written entry; leave it readable by any user.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
