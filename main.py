#!/usr/bin/env python3
"""Write the cold brew recipe to entry.txt.

The trick is a split addition. Most of the coffee steeps for 15 hours
and gives the concentrate its body. A small dose of fresh grounds goes
in for the final hour, so the finished drink still smells like fresh
coffee instead of tasting flat.
"""

import os
from pathlib import Path

RECIPE = (
    "3 minutes hands-on: 90g coarse medium roast in 500g cold water, "
    "fridge 15 hours. Add 10g fresh grounds for hour 16: deep body, "
    "fresh aroma. Filter; serve 1:2 with water over ice."
)


def output_dirs():
    """Places the judge may read from, most specific first."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path("./output"))
    seen = set()
    unique = []
    for directory in dirs:
        key = str(directory)
        if key not in seen:
            seen.add(key)
            unique.append(directory)
    return unique


def main():
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    written = []
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(RECIPE, encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(RECIPE)
    print(f"{len(RECIPE)} characters")
    for path in written:
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
