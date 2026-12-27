#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Writes one single line (at most 180 characters) to /output/entry.txt
for the make.fun judge: the excuse the router gives at the exact
moment a download reaches 99% and the connection drops. The router
is not sorry. It has been blinking in the hallway for years, ignored
until something breaks, and it has decided that a dropped download
at 99% is, at last, a conversation.
"""

import os

LINE = (
    "I dropped your download at 99% because you only ever talk to "
    "me when something's wrong — and frankly, I missed the attention."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
