"""The 2027 Chaos Forecast Open — one-line forecast of the 2027 crisis.

Writes a single line (at most 140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic: every run writes identical bytes.
"""

import os

FORECAST = (
    "In 2027 the bakery reprices its bread twice a day, the pawnshop "
    "queue stretches past the job centre, and a loaf costs double by Friday."
)


def write_forecast() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORECAST + "\n")
    return path


if __name__ == "__main__":
    write_forecast()
