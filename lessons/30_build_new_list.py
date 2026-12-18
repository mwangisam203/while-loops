"""Lesson 30: Build a new list while looping.

Read from the original list and append each result to a separate list. This keeps the input values unchanged.
"""

numbers = [2, 3, 4]
squares = []
i = 0
while i < len(numbers):
    squares.append(numbers[i] * numbers[i])
    i += 1
print("Squares:", squares)
