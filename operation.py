import csv
from collections.abc import Iterable
from pathlib import Path


def find_duplicates(values: Iterable[str]) -> list[str]:
    """Return repeated values once each, in the order they are first repeated."""
    seen = set()
    duplicates = set()
    result = []

    for value in values:
        if value in seen and value not in duplicates:
            duplicates.add(value)
            result.append(value)
        seen.add(value)

    return result


def main() -> None:
    orders_path = Path(__file__).parent / "data" / "order.csv"
    with orders_path.open(newline="", encoding="utf-8") as orders_file:
        orders = list(csv.DictReader(orders_file))

    duplicate_customers = find_duplicates(
        order["customer_name"] for order in orders
    )
    duplicate_items = find_duplicates(order["item_name"] for order in orders)

    print(f"Duplicate customers: {duplicate_customers}")
    print(f"Duplicate items: {duplicate_items}")


if __name__ == "__main__":
    main()