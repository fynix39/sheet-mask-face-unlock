"""One line: a bug report whose reporter is plainly the problem."""

import os

LINE = (
    "Your app won't recognize my face in a sheet mask, even after I "
    "cut bigger eye holes"
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, never only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
