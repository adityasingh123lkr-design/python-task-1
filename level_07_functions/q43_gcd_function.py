"""Task 1 - Level 7 - Q43: Write a function to calculate the GCD of two numbers."""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two integers using Euclid's algorithm."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def main() -> None:
    num1 = int(input("Enter first integer: "))
    num2 = int(input("Enter second integer: "))
    print(f"GCD of {num1} and {num2} is {gcd(num1, num2)}")


if __name__ == "__main__":
    main()
