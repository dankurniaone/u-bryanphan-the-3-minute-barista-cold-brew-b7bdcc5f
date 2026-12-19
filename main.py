#!/usr/bin/env python3
"""Write the cold brew concentrate recipe where the judge reads it.

Ninety grams of breadcrumb-coarse coffee, five hundred grams of
cold water, fourteen hours in the fridge. The recipe itself is the
entry; this program only has to land it in the output file, at most
180 characters, standard library only.
"""
import os
from pathlib import Path

RECIPE = (
    "90g breadcrumb-coarse medium roast, 500g cold water, jar. "
    "Stir once, cover, fridge 14h. Paper-filter, drip dry, never "
    "squeeze. Serve 1:2 over ice; pinch of salt kills bitterness."
)


def output_dirs():
    dirs = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        dirs.append(Path(env))
    dirs.append(Path("/output"))
    dirs.append(Path.cwd() / "output")
    seen, unique = set(), []
    for d in dirs:
        if d not in seen:
            seen.add(d)
            unique.append(d)
    return unique


def check_recipe():
    # Every element the brief asks for, present in the text itself:
    # grams, grind cue, steep time, dilution and the anti-bitter secret.
    for token in ("90g", "500g", "breadcrumb-coarse", "14h", "1:2",
                  "never squeeze", "pinch of salt"):
        if token not in RECIPE:
            raise SystemExit("recipe is missing " + token)


def main():
    check_recipe()
    if not 1 <= len(RECIPE) <= 180:
        raise SystemExit("recipe breaks the 180 character cap")
    written = []
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(RECIPE, encoding="utf-8")
            written.append(str(path))
        except OSError:
            continue
    if not written:
        raise SystemExit("entry.txt could not be written anywhere")
    print(RECIPE)
    print(len(RECIPE), "characters, wrote", ", ".join(written))


if __name__ == "__main__":
    main()
