"""make.fun entry for "The Houseplant's Complaint, One Line".

A thirsty houseplant finally texts its owner after seven days with no water.
This script writes that one message into entry.txt for the judge to read.
"""

import os

ENTRY = "hey. it's me. the plant. day 7, no water. i've started drinking my own tears. please advise."

LIMIT = 140


def run():
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, (
        f"entry length must sit between 1 and {LIMIT} characters, got {len(line)}"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    run()

# The judge reads entry.txt only; nothing else in this repo is scored.
