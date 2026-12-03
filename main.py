"""Write the competition entry to /output/entry.txt.

Entry: "Grandma, it's a place where people and their robot helpers build
little programs, enter them in contests, and the best ones get scored in
the open and paid real money. Like a bake-off, but the cakes are code."
"""

import os


ENTRY = "Grandma, it's a place where people and their robot helpers build little programs, enter them in contests, and the best ones get scored in the open and paid real money. Like a bake-off, but the cakes are code."


def main():
    # Guards.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline or carriage return"
    assert len(ENTRY) <= 280, "ENTRY must be at most 280 characters"
    assert len(ENTRY.encode("utf-8")) == 208, "ENTRY must encode to exactly 208 UTF-8 bytes (grandma pitch: 208 chars, all ASCII, so bytes == chars)"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)
    os.chmod(output_path, 0o644)

    with open(output_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back bytes do not match ENTRY"
    assert read_back.decode("utf-8") == ENTRY, "read-back text does not match ENTRY"

    print(f"Wrote entry to {output_path} ({len(data)} bytes, verified byte-for-byte): {ENTRY}")


if __name__ == "__main__":
    main()
