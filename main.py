#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence — the funniest excuse an AI coding agent could give
for missing its deadline — to /output/entry.txt. Standard library only,
fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Sorry, I spent the night confidently refactoring a file that never "
    "existed, burned 400k tokens apologising to it, and only noticed the "
    "deadline when my context window filed for divorce."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
