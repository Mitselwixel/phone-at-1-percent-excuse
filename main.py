#!/usr/bin/env python3
"""Write the dying phone's one excuse to /output/entry.txt."""

import os

LINE = (
    "I had power for one last 'send charger' text - "
    "you spent it opening the camera to film my death."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and LINE.isascii()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
