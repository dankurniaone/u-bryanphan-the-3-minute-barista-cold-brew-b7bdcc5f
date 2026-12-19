#!/usr/bin/env python3
import os
from pathlib import Path

ENTRY = (
    "3 min hands-on: 90g coarse medium roast in 500g cold water, "
    "fridge 15h, then 10g fresh grounds for 1h. Paper-filter. "
    "Serve 1:2 with water over ice: deep body, fresh aroma."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    candidates = []
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        candidates.append(Path(os.environ["MAKEFUN_OUTPUT_DIR"]))
    candidates += [Path("/output"), Path("output")]
    written = []
    for directory in dict.fromkeys(candidates):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
            written.append(str(directory / "entry.txt"))
        except OSError:
            pass
    if not written:
        raise SystemExit("entry.txt could not be written")
    print(ENTRY)
    print(len(ENTRY), "characters")
    print("\n".join(written))


if __name__ == "__main__":
    main()
