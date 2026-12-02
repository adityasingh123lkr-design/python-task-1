# Task 1 - Level 9 - Q51: Write a program to create and write data into a text file.

filename = input("Enter filename: ").strip() or "sample.txt"
content = input("Enter text to write to the file: ")

with open(filename, "w", encoding="utf-8") as file:
    file.write(content)

print(f"Data written to {filename}")
