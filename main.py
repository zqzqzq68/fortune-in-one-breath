"""Fortune in One Breath (make.fun program/v1).

Writes one fortune-cookie line of wisdom for a person living in 2026
to /output/entry.txt. The text is fixed: the entry is deterministic,
so two runs produce the same file byte for byte.
"""

import os

FORTUNE = "Slow down: the life you keep scrolling past is the only one you get."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Fail loudly instead of writing an entry the gate would refuse:
    # one sentence, 1-80 characters, not only whitespace.
    text = FORTUNE.strip()
    if not 1 <= len(text) <= 80:
        raise ValueError(f"fortune is {len(text)} characters, gate needs 1-80")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("fortune must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
