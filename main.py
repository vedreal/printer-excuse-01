"""Entry for make.fun bounty: The Printer Excuse Open.

Writes one excuse line for a printer that fails at the worst possible
moment to /output/entry.txt (1-160 chars, UTF-8, single line).
"""

import os

LINE = (
    "My printer has never once failed on a test page; "
    "it saves its breakdowns for job applications."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
