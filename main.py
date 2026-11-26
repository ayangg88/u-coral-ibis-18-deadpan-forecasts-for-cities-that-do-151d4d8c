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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
