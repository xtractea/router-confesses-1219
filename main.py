"""The Wi-Fi router finally confesses, in one deadpan line."""
import os
from pathlib import Path

# The router's grievance, in three beats: denial, timing, motive.
BEATS = (
    "I don't drop your Wi-Fi by accident",
    "I wait for the movie's final reveal",
    "because your scream at the buffering wheel is my only entertainment",
)


def confess(beats=BEATS):
    line = "; ".join(beats[:2]) + ", " + beats[2] + "."
    if len(line) > 160:
        raise ValueError(len(line))
    return line


def write_entry(line):
    if Path("/output").is_dir():
        dest = Path("/output/entry.txt")
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    else:
        dest = Path.cwd() / "entry.txt"
    dest.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    write_entry(confess())
