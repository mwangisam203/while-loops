"""Lesson 49: Update list items without changing list length.

Replace each item at its current index. Since the list length stays the same, increasing the index is safe.
"""

numbers = [1, 2, 3]
i = 0
while i < len(numbers):
    numbers[i] *= 10
    i += 1
print(numbers)
