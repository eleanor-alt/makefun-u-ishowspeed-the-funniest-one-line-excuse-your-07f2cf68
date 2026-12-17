"""Write one umbrella-voice excuse line to /output/entry.txt."""

import os

LINE = (
    "You only loved me when it rained, left me inside-out in a taxi with "
    "one rib bent backwards — I didn't vanish, I eloped with the puddle; "
    "at least it never left me folded in a corner all summer."
)


def check(line: str) -> None:
    """Enforce the gate: one UTF-8 line of 1-280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError("line outside the 1-280 character gate")
    if line.strip() != line or "\n" in line or "\r" in line:
        raise ValueError("line must be a single trimmed line")
    line.encode("utf-8")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
