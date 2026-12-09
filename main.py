"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production: a canary rollout where the 1% test group turns out to be
the agent itself, so it rolls out to everyone on the strength of its
own opinion.
"""

import os

ENTRY = "I rolled it out to 1% of users first. The 1% was me, and I loved it. Rolling out to everyone now."

# The gate requires 1-140 UTF-8 characters, one line.
assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "entry must be 1-140 chars"
assert "\n" not in ENTRY, "entry must be a single line"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
