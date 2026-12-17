import os

LINE = (
    "Blame your cat, not me: she paid me in warm laundry to pin you "
    "till 8:40 — tell your boss I was just the getaway pillow."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
