"""Self-Incriminating Bug Line — make.fun entry.

Writes one funny bug-report subject line (at most 200 characters)
whose reporter is obviously the one at fault, to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "App deleted all my photos right after I freed up space "
    "by deleting all my photos"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
