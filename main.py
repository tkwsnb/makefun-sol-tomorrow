from pathlib import Path

PRICE_CALL = "SOL closes tomorrow at $56.40"
CATALYST = (
    "thin books, no bid stepping in, and the $57 shelf is the last line "
    "before sellers chase stops below it."
)
ENTRY = ": ".join((PRICE_CALL, CATALYST))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
