#!/usr/bin/env python3
"""Write one line for "Letter to Your Future Self: One Crypto Lesson" to /output/entry.txt.

The line is "The Night I Sold at the Bottom": a short letter to my future self about one crypto lesson. 288 characters,
inside the competition gate of 1-500 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Dear future me, remember the night you sold at the bottom because the chart was red and your hands were shaking, then bought it back higher the next morning. The lesson was never the price; it was the panic. Next time close the app, sleep, and let the morning decide. — Me, still learning"""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
