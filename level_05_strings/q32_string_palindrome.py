# Task 1 - Level 5 - Q32: Write a program to check whether a string is a palindrome.

text = input("Enter a string: ")
cleaned = text.lower().replace(" ", "")

if cleaned == cleaned[::-1]:
    print(f'"{text}" is a palindrome.')
else:
    print(f'"{text}" is not a palindrome.')
