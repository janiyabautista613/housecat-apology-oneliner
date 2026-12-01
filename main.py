"""Housecat's one-line apology: writes the entry to entry.txt.

Output path: MAKEFUN_OUTPUT_DIR (grader) > OUTPUT_DIR > /output.
"""
import os

LINE = "I apologise for knocking your coffee onto the keyboard, but you never offer me a sip, so I assumed the keyboard was thirsty too."


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
