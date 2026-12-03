"""Write the one-line office joke to entry.txt."""

import os
from pathlib import Path

JOKE = (
    "The deadline moved up a week, so I moved my panic up a week; "
    "we're both on schedule."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"

    payload = JOKE.encode("utf-8")
    entry.write_bytes(payload)

    readback = entry.read_bytes()
    assert readback == payload, "entry.txt did not round-trip byte for byte"

    text = readback.decode("utf-8")
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, outside 1-200"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


if __name__ == "__main__":
    main()
