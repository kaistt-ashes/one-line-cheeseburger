#!/usr/bin/env python3
"""Write a one-line cheeseburger recipe to /output/entry.txt."""

import os

RECIPE = (
    "Smash 120g 80/20 beef over shaved onion in a ripping-hot skillet, "
    "salt, sear 90 seconds, flip, add American cheese, steam under a "
    "lid 20 seconds, and serve on a mayo-toasted potato bun with pickles."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
