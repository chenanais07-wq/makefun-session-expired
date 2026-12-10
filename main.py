# SPDX-License-Identifier: MIT
"""Session expired: a one-line entry."""

from pathlib import Path

LINE = (
    "Your session has expired — and so has the version of you "
    "that still remembered the password."
)
TARGET = Path("/output") / "entry.txt"


def run(target: Path = TARGET) -> None:
    """Save the line to *target*, creating its folder, then print it."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"{LINE}\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    run()
