#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift — one line, max 200 chars."""
import os

ENTRY = (
    "Ho ho ho—oops! The reindeer swapped your gift with Grandpa's, "
    "so enjoy the denture cream; he's absolutely thrilled with your hoverboard."
)


def main() -> None:
    assert ENTRY, "entry must be non-empty"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, max 200"
    # Validate the entry round-trips cleanly as UTF-8 (e.g. the em dash).
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry must be valid UTF-8"
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            print(f"Wrote {len(ENTRY)} chars to {path}")
            print(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
