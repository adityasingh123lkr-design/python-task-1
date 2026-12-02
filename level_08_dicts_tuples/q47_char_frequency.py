"""Task 1 - Level 8 - Q47: Write a program to count the frequency of characters in a string using a dictionary."""


def char_frequency(text: str) -> dict[str, int]:
    """Return a dictionary mapping each character in text to its occurrence count."""
    freq: dict[str, int] = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def main() -> None:
    text = input("Enter a string: ")
    print("Character frequencies:", char_frequency(text))


if __name__ == "__main__":
    main()
