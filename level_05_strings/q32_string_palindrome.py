"""Task 1 - Level 5 - Q32: Write a program to check whether a string is a palindrome."""


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards (case-insensitive)."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    text = input("Enter a string: ")
    if is_palindrome(text):
        print(f'"{text}" is a palindrome.')
    else:
        print(f'"{text}" is not a palindrome.')


if __name__ == "__main__":
    main()
