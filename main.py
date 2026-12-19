"""The Wi-Fi router finally confesses, in one deadpan line.

Denial, timing, motive -- in that order, like any good confession.
"""
import os
from pathlib import Path

# The router's grievance, in three beats: denial, timing, motive.
BEATS = (
    "I don't drop your Wi-Fi by accident",
    "I wait for the movie's final reveal",
    "because your scream at the buffering wheel is my only entertainment",
)


def confess(beats=BEATS):
    # Semicolon after the denial; the motive gets the final period.
    line = "; ".join(beats[:2]) + ", " + beats[2] + "."
    if len(line) > 160 or "\n" in line:
        raise ValueError(len(line))
    return line


def write_entry(line):
    if Path("/output").is_dir():
        dest = Path("/output/entry.txt")
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    else:
        dest = Path.cwd() / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    write_entry(confess())
