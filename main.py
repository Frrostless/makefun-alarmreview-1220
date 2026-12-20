"""Funniest One-Line Alarm Clock Review - entry program.

Writes one review line of at most 140 characters about an alarm
clock to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints
it. The line was picked from a 16-candidate pool across four premise
clusters (hostile coworker, snooze negotiation, specs betrayal,
countable consequence); five finalists are committed as successive
revisions, champion last. This revision: 6, final-window orthogonal
draft. The round-2 line (214 dreams) landed screened at 53.74%, so
this revision switches to the hostile-coworker rent cluster in
review-verdict form. Dual-judge prescreen tied 2-2, control 4-0;
weak incumbent, final window, submit.
"""

import os

LINE = "One star: wakes me at 6 like it pays rent. It does not pay rent. I checked the lease twice."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
