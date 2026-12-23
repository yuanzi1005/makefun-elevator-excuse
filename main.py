"""One-line excuse from an elevator stopped between floors.

The entry is written to /output/entry.txt when that directory is
available, and always echoed to stdout.
"""

import os

ENTRY = (
    "I stopped between 7 and 8: the guy on 7 treats my alarm "
    "button like snooze, so I gave him ninety seconds to "
    "listen to himself breathe."
)


def main() -> None:
    # One line, first person, at most 160 characters.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)  # stdout mirrors entry.txt


if __name__ == "__main__":
    main()
