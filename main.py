import os

ENTRY = (
    "Sift fines, no bitterness: 100g coarse medium roast (sea salt)"
    "+500g cold water (1:5) in jar. Stir 30s, fridge 4°C 18h. "
    "Paper-filter, don't squeeze. Serve 1:2: 100g+200g cold water"
)


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
