"""Task 1 - Level 9 - Q51: Write a program to create and write data into a text file."""

from pathlib import Path


def write_to_file(filepath: str | Path, content: str) -> Path:
    """Create (or overwrite) a text file at filepath and write content to it."""
    path = Path(filepath)
    path.write_text(content, encoding="utf-8")
    return path


def main() -> None:
    filename = input("Enter filename (default: sample.txt): ").strip() or "sample.txt"
    content = input("Enter text to write to the file: ")
    written_path = write_to_file(filename, content)
    print(f"Successfully wrote data to {written_path.resolve()}")


if __name__ == "__main__":
    main()
