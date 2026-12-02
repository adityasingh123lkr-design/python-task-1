"""Task 1 - Level 3 - Q18: Write a program to calculate the factorial of a number."""


def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer using a loop."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main() -> None:
    num = int(input("Enter a non-negative integer: "))
    try:
        print(f"Factorial of {num} is {factorial(num)}")
    except ValueError as err:
        print(err)


if __name__ == "__main__":
    main()
