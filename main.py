"""Write the one-line codebase roast to /output/entry.txt."""

import os

LINE = (
    "That 94% test coverage comes from mocking the database, the API, and "
    "the function under test, then asserting the mock returned what you "
    "told it to."
)


def _write(path: str) -> None:
    """Write the line plus a trailing newline, world-readable."""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"

    try:
        _write("/output/entry.txt")
    except OSError:
        # Local runs have no /output; the grader sandbox does.
        _write("./entry.txt")


if __name__ == "__main__":
    main()
