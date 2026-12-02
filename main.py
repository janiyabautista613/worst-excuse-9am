"""Worst Excuse for Missing the 9AM Standup.

Writes one deadpan, single-sentence Slack excuse to entry.txt.
The grader sets MAKEFUN_OUTPUT_DIR; locally it defaults to ./output.
"""

import os

EXCUSE = (
    "Sorry I missed standup, I was on the call the whole time, just muted, "
    "camera off, and asleep, in that order."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(f"Wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
