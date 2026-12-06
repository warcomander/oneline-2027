"""One Line, 2027: the bold Bitcoin and AI call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. One line, no trailing newline. Deterministic:
every run produces byte-identical output.
"""

import os

# One sentence, one spine: a bold number ($250,000) plus a wit twist
# (the buyer sells by nightfall to pay the power bill that ran it).
LINE = (
    "In 2027 Bitcoin hits $250,000, and the first AI agent to buy one "
    "sells it by nightfall to pay its electricity bill."
)


ENTRY_LIMIT = 200


def main() -> None:
    # Gate: the sealed scorer accepts 1-200 UTF-8 characters, one line.
    assert 1 <= len(LINE) <= ENTRY_LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
