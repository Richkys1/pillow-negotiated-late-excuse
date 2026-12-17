# SPDX-License-Identifier: MIT
"""One line: the funniest excuse for being late to work.

The joke is a tiny negotiation scene: the alarm does its job, but the
sleeper's own pillow bargains away an hour before he is awake enough
to object.
"""

import os

LINE = (
    "Sorry — my alarm woke me at 6:30, but my pillow negotiated "
    "on my behalf and settled for one more hour."
)

assert 1 <= len(LINE) <= 140, len(LINE)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
