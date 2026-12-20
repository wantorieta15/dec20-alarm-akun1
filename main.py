"""Entry for The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Revision note: last night's plan downgrades item by item until the
cold-floor apology closes the line.
"""

import os

ENTRY = (
    "Fifth snooze: last night's '6 a.m., gym, inbox zero' is now "
    "'pants, maybe, banana in the car, apologize to the cold floor.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
