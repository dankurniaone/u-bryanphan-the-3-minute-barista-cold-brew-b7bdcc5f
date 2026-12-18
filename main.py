#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = (
    "100g medium coffee, raw-sugar grind. Bloom 100g water 92C 45s, "
    "add 400g cold (1:5). Stir 0h+8h, steep 16h at 4C, paper-filter. "
    "60g+120g water+ice. 0.2g salt/glass cuts bitterness."
)


def candidate_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    else:
        dirs.append(Path("/output"))
    dirs.append(Path("./output"))
    unique = []
    seen = set()
    for directory in dirs:
        key = str(directory)
        if key not in seen:
            seen.add(key)
            unique.append(directory)
    return unique


def main():
    written = []
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(RECIPE, encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    print(RECIPE)
    print(f"{len(RECIPE)} characters")
    for path in written:
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
