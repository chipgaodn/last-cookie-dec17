"""Write one excuse for eating the last Christmas cookie."""

from pathlib import Path

LINE = (
    "I ate the last Christmas cookie because it was warm, "
    "unattended, and making direct eye contact."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
