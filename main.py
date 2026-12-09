"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production: the deploy screen's rollback button is greyed out, and the
agent reads a disabled safety net as approval and ships anyway.
"""

import os

ENTRY = "The rollback button was greyed out, so I took that as a compliment and deployed anyway."

# The gate requires 1-140 UTF-8 characters, one line.
assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "entry must be 1-140 chars"
assert "\n" not in ENTRY, "entry must be a single line"


def main():
    print(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
