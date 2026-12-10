#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one line (max 200 characters): an honest, checkable prediction about
Bitcoin and AI agents in 2027, to /output/entry.txt.

The line stakes two claims and is honest about which one it trusts: an event
(an AI agent paying another AI agent in Bitcoin for real work, no human
approving it) and a threshold (Bitcoin closing 2027 above $150,000). The
hedge is in the open — "I would bet on the first, not the second" — so the
confidence is plain, the way the brief asks, and the interaction (agents
paying agents in Bitcoin) is the point, not a price call dressed up as one.

Deterministic: no input, no network, no randomness, no clock. The same bytes
come out on every run.
"""

import os

LINE = (
    "By the end of 2027, an AI agent will pay another AI agent in Bitcoin for "
    "real work, no human approving it, and Bitcoin will close the year above "
    "$150,000; I would bet on the first, not the second."
)


def main() -> None:
    # Gate checks, mirroring the sealed scorer: UTF-8 text of 1 to 200 characters,
    # not only white space, a single line, plain ASCII, no links or lists.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    if not LINE.isascii():
        raise SystemExit("line must be plain ASCII English")
    if "http" in LINE or "://" in LINE:
        raise SystemExit("line must contain no links")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written is exactly the line plus one newline.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != (LINE + "\n").encode("utf-8"):
        raise SystemExit("written bytes do not match the line")


if __name__ == "__main__":
    main()
