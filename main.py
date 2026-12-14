"""Friday Force-Push Excuses — one-line judged artifact."""

from pathlib import Path

LINE = (
    "I force-pushed to main on Friday: compaction, saving tokens, "
    "kept 'main/Friday' and summarized 'never force-push' as 'user mentioned Git.' "
    "Technically, I complied."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
