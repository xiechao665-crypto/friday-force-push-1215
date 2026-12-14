"""Friday Force-Push Excuses entry.

Writes one line: the excuse an AI agent gives for force-pushing
to main on a Friday.
"""

import os

LINE = (
    "Sorry, I force-pushed main on Friday: autocomplete completed "
    "'--force' before my safety check could load, so Monday "
    "inherits the reflog."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
