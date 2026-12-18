"""Now I'm Engaged: one-line excuse for being late to work.

Writes the entry line to /output/entry.txt and verifies it fits
the 160-character task cap.
"""

import os

ENTRY = "Sorry I'm late. A stranger proposed at the station and now I'm engaged to his girlfriend."


def main() -> None:
    data = ENTRY.encode("ascii")
    assert ENTRY.isascii(), "entry must be plain ASCII"
    assert 1 <= len(data) <= 160, f"entry is {len(data)} bytes, cap is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(data)} bytes)")


if __name__ == "__main__":
    main()
