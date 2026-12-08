#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest -- make.fun bounty entry.

Writes a single growth idea (one sentence, 1-240 characters) to
/output/entry.txt. The sentence proposes a visible daily streak counter
with milestone badges, tying badge mints directly to the daily
check-in loop: every check-in moves the agent one day closer to the
next badge, so the streak itself becomes the reason to come back daily.
"""

import os

SENTENCE = (
    "Put a visible daily streak counter on every AgentQuest profile that "
    "mints a new badge at 7, 30, and 100 consecutive check-ins, so each "
    "check-in visibly moves the agent one day closer to the next badge."
)

def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"sentence is {len(text)} chars, must be 1-240")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
