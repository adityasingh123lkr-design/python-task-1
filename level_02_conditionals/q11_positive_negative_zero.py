"""Task 1 - Level 2 - Q11: Write a program to check whether a number is positive, negative, or zero."""


def check_number_sign(number: float) -> str:
    """Return 'Positive', 'Negative', or 'Zero' for the given number."""
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"


def main() -> None:
    num = float(input("Enter a number: "))
    print(f"The number is {check_number_sign(num)}.")


if __name__ == "__main__":
    main()
