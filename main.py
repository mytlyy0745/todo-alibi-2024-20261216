"""The 2024 TODO Alibi — a make.fun judged-artifact entry.

Writes one original line to /output/entry.txt, falling back to
./entry.txt when /output is not available.
"""

from pathlib import Path

LINE = (
    "My alibi is the 2024 TODO: I assigned it to future me, then "
    "upgraded before we met—so every version since can honestly say, "
    "'Never seen him; try the next release.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        target = Path("./entry.txt")
        target.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"{len(LINE)} characters -> {target}")


if __name__ == "__main__":
    main()
