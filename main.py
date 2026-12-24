"""One-line excuse for being late to work.

The line is built around a workplace ritual everyone recognises:
the badge that will not scan. Instead of traffic or an alarm clock,
the delay comes from security demanding proof of employment, and
the proof that settles it is complaining about the office printer --
the one credential no outsider would think to fake. The twist lands
in the final clause, the whole excuse is speakable in one breath at
a desk, and it stays well inside the 140-character gate.
"""

import os

EXCUSE = (
    "Sorry I'm late: my badge wouldn't scan, so security made me "
    "prove I work here by complaining about the printer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
