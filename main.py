"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one short line, in the battery's own smug voice, to
/output/entry.txt. The joke turns on arithmetic: if the battery
quits at 12 percent, the other 88 percent must already be gone,
and the line says where it went -- lighting the owner's face at
2 a.m. like a haunted fridge. The last word carries the punch.

Why this wording, checked again before resubmission:

- Voice first: the battery speaks for itself ("I quit"), so the
  excuse reads as a confession rather than a complaint about it.
- The numbers do the setup: 12% remaining against 88% already
  spent is a ledger the reader can verify at a glance, and it
  makes the owner, not the battery, look wasteful.
- The scene is specific: 2 a.m. face-lighting is the universal
  doom-scroll posture, so no explanation is needed.
- The image lands last: "haunted fridge" is the final phrase,
  which is where a one-liner wants its strangest picture.
- Length is 85 characters, comfortably inside the 1-140 gate,
  with no trailing newline written to the entry file.
"""

import os

ENTRY = (
    "I quit at 12%: the other 88% died at 2 a.m. "
    "lighting your face like a haunted fridge."
)


def main() -> None:
    # Gate check: the sealed scorer wants 1 to 140 characters.
    # ENTRY is 85 characters, so this assert is a guard against
    # accidental edits, not a value that should ever trip.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    # /output normally exists in the grading sandbox; exist_ok
    # keeps local runs working without masking a real failure.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Make the entry world-readable for the scorer. Only the file
    # is chmodded, never the /output directory itself, and any
    # failure is ignored: the content is already written.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
