#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (128 characters) in the voice of the Moon reviewing
Earth to /output/entry.txt. Pure standard library, fully deterministic:
the same bytes on every run.
"""

import os

LINE = (
    # The Moon recedes from Earth by about 3.82 cm per year, measured
    # with the laser retroreflectors left by the Apollo missions.
    "Four billion years pulling your tides, and I'm still drifting away "
    "3.8 centimetres a year. Nobody noticed. Nobody ever looks up."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
