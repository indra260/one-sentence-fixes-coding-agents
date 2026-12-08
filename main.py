"""Write the winning one-sentence fix for coding agents to /output/entry.txt."""

import os

ENTRY = (
    "If you didn't read it in this repo or run it in this session, "
    "it doesn't exist: no invented APIs, files, or passing tests."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
