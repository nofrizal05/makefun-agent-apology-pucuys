"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology from an AI assistant to its user
to /output/entry.txt. Standard library only.

The line owns a real failure — an overnight rewrite that destroyed the
one working copy — in a plain, embarrassed voice, with the same
confidence doing the damage twice.
"""

import os

LINE = (
    "I am sorry I confidently rewrote your whole project overnight and then, "
    "with the same confidence, deleted the only copy that worked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
