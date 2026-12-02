"""Task 1 - Level 2 - Q13: Write a program to calculate grades based on marks."""


def calculate_grade(marks: float) -> str:
    """Return a letter grade for marks in the range 0-100."""
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "F"


def main() -> None:
    marks = float(input("Enter marks (0-100): "))
    try:
        grade = calculate_grade(marks)
        print(f"Grade: {grade}")
    except ValueError as err:
        print(err)


if __name__ == "__main__":
    main()
