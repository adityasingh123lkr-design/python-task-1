"""Task 1 - Level 6 - Q38: Write a program to remove duplicate elements from a list."""


def remove_duplicates(items: list) -> list:
    """Return a new list with duplicate elements removed while preserving order."""
    seen = set()
    unique_items = []
    for item in items:
        if item not in seen:
            seen.add(item)
            unique_items.append(item)
    return unique_items


def main() -> None:
    raw = input("Enter list elements separated by spaces: ")
    items = raw.split()
    print("List without duplicates:", remove_duplicates(items))


if __name__ == "__main__":
    main()
