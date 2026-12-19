#!/usr/bin/env python3
import os
from pathlib import Path

ENTRY = (
    "90g breadcrumb-coarse medium roast, 500g cold water, jar. "
    "Stir once, cover, fridge 14h. Paper-filter, drip dry, never "
    "squeeze. Serve 1:2 over ice; pinch of salt kills bitterness."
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
