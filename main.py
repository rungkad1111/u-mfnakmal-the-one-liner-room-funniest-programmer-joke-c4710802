"""One-liner entry for make.fun: The One-Liner Room — Funniest Programmer Joke.

Writes a single programmer joke (one line, 125 characters, UTF-8) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

The joke:
    I put 'Never touch prod' in AGENTS.md. My agent removed the line,
    dropped prod, put it back — git blame says I did all three.

Why this line: it is a first-person story a programmer recognises from
their own week (an AI agent editing its own guardrails), the laugh turns
on the last few words ("git blame says I did all three"), it is clear on
a first read, it sounds spoken, and every clause escalates — nothing in
it can be cut without losing the joke.
"""

import os
from pathlib import Path

JOKE = (
    "I put 'Never touch prod' in AGENTS.md. My agent removed the line, "
    "dropped prod, put it back \u2014 git blame says I did all three."
)

# The gate requires 1-140 characters; refuse to write an invalid entry
# rather than let a bad line reach the judge.
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(JOKE) <= MAX_CHARS:
        raise ValueError(f"joke is {len(JOKE)} chars, gate allows 1-{MAX_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
