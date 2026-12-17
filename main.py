"""One-line excuse for eating the last Christmas cookie (at most 120 characters)."""

LINE = "I ate the last cookie before it went stale and started telling the others things."


def main() -> None:
    assert len(LINE) <= 120
    print(LINE)


if __name__ == "__main__":
    main()
