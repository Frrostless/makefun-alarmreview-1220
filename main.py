"""Funniest One-Line Alarm Clock Review - entry program.

Writes one review line of at most 140 characters about an alarm
clock to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints
it. The line was picked from a 16-candidate pool across four premise
clusters (hostile coworker, snooze negotiation, specs betrayal,
countable consequence); five finalists are committed as successive
revisions, champion last. This revision: 3 of 5, sunrise screams.
"""

import os

LINE = "Bought it for the gentle sunrise feature. It screams at 6:00 like the sun owes it money."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
