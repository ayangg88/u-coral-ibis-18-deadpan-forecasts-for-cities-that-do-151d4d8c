"""Deadpan forecast for Vexford, a city that does not exist.

Writes one line (113 characters) to /output/entry.txt: a straight-faced
evening forecast with a concrete, absurd detail delivered like a real
broadcast line.
"""

import os

FORECAST = (
    "Tonight in Vexford: freezing fog, a wind chill of minus 12, "
    "and the town's only sunbeam booked solid until March."
)


def main():
    # Gate: the entry must be one line of 1-160 UTF-8 characters.
    encoded = FORECAST.encode("utf-8")
    assert 1 <= len(encoded) <= 160, (
        f"entry must be 1-160 UTF-8 chars, got {len(encoded)}"
    )
    assert "\n" not in FORECAST and "\r" not in FORECAST, (
        "entry must be a single line"
    )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
