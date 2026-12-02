"""Task 1 - Level 10 - Q56: Write a program to handle division by zero using exception handling."""


def safe_divide(numerator: float, denominator: float) -> float | None:
    """Divide numerator by denominator, handling ZeroDivisionError gracefully."""
    try:
        return numerator / denominator
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None


def main() -> None:
    try:
        num = float(input("Enter numerator: "))
        den = float(input("Enter denominator: "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    result = safe_divide(num, den)
    if result is not None:
        print(f"Result: {result}")


if __name__ == "__main__":
    main()
