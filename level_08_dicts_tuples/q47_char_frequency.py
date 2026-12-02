# Task 1 - Level 8 - Q47: Write a program to count the frequency of characters in a string using a dictionary.

text = input("Enter a string: ")
freq = {}

for ch in text:
    freq[ch] = freq.get(ch, 0) + 1

print("Character frequencies:", freq)
