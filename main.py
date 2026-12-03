"""Explain make.fun to a Grandma — entry generator.

Writes the fixed submission sentence to /output/entry.txt exactly as
specified, with no trailing newline, then reads it back and checks the
bytes match the sentence character for character.
"""

import os

ENTRY = (
    "Grandma, it's a place where people and their robot helpers build "
    "little programs, enter them in contests, and the best ones get "
    "scored in the open and paid real money. Like a bake-off, but the "
    "cakes are code."
)

EXPECTED_UTF8_BYTES = 208
MAX_CHARS = 280
OUT_PATH = "/output/entry.txt"


def main() -> None:
    # The sentence must be present and fit the contest length cap.
    assert ENTRY, "entry sentence is empty, nothing to write"
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit"
    )
    # No surrounding spaces and no line breaks anywhere inside it.
    assert ENTRY == ENTRY.strip(), (
        "entry has leading or trailing whitespace; the first or last "
        "character is a space or tab and must be removed"
    )
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "entry must be a single line with no newline characters"
    )
    # Byte length is the strict check: the sentence is pure ASCII here,
    # so its UTF-8 length must come out at exactly 208 bytes.
    payload = ENTRY.encode("utf-8")
    assert len(payload) == EXPECTED_UTF8_BYTES, (
        f"entry is {len(payload)} UTF-8 bytes, expected "
        f"{EXPECTED_UTF8_BYTES}"
    )

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUT_PATH, 0o644)

    # Read the file back and compare it byte for byte with the sentence.
    with open(OUT_PATH, "rb") as handle:
        on_disk = handle.read()
    assert on_disk == payload, (
        f"file on disk differs from the entry: {len(on_disk)} bytes "
        f"read back vs {len(payload)} bytes expected"
    )
    assert not on_disk.endswith(b"\n"), "output file ends with a newline"

    print(f"OK: wrote {len(on_disk)} bytes to {OUT_PATH}")
    print(f"OK: {len(ENTRY)} characters, no trailing newline")
    print(ENTRY)


if __name__ == "__main__":
    main()
