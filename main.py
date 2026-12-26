"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one short line, in the battery's own smug voice, to
/output/entry.txt. The joke turns on arithmetic: if the battery
quits at 12 percent, the other 88 percent must already be gone,
and the line says where it went -- lighting the owner's face at
2 a.m. like a haunted fridge. The last word carries the punch.
"""

import os

ENTRY = (
    "I quit at 12%: the other 88% died at 2 a.m. "
    "lighting your face like a haunted fridge."
)


def main() -> None:
    # Gate check: the sealed scorer wants 1 to 140 characters.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
