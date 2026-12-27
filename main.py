"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Prints exactly one line: the excuse the Wi-Fi router gives at the
exact moment a download reaches 99% and the connection drops.
"""

LINE = (
    "99% is included in your plan. "
    "The final 1% was denied for excessive optimism; please stand closer."
)


def validate(line: str) -> str:
    """Return the line unchanged if it obeys the one-line rules."""
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 180:
        raise ValueError(f"line is {len(line)} characters; limit is 180")
    return line


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
