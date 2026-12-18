"""Lesson 29: Find the largest value.

Start with the first value as the current largest, then replace it whenever you find a bigger one. This example expects a non-empty list.
"""

numbers = [4, 12, 7, 9]
largest = numbers[0]
i = 1
while i < len(numbers):
    if numbers[i] > largest:
        largest = numbers[i]
    i += 1
print("Largest:", largest)
