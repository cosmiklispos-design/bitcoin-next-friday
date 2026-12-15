import os

ENTRY = (
    "BTC next Friday: $44,180 - long liquidations are still clearing into "
    "thin year-end books, so bounces get sold before spot bids can rebuild."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
