"""The Houseplant's Long Memory: one polite, cutting line."""

import os

LINE = (
    "Lovely of you to visit the windowsill — the spider plant was watered "
    "on Tuesday; I was called “low maintenance,” so I let go of a leaf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
