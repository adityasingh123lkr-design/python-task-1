"""Task 1 - Level 1 - Q2: Write a program to add two numbers entered by the user."""


def add_numbers(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def main() -> None:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = add_numbers(num1, num2)
    print(f"Sum: {result}")


if __name__ == "__main__":
    main()
