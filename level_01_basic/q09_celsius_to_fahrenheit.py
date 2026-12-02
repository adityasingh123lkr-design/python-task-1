"""Task 1 - Level 1 - Q9: Write a program to convert temperature from Celsius to Fahrenheit."""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def main() -> None:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius}°C = {fahrenheit:.2f}°F")


if __name__ == "__main__":
    main()
