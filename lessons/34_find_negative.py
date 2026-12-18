"""Lesson 34: Use a flag to remember what you found.

A flag stores a yes-or-no result. Once a negative number is found, the condition lets the loop stop.
"""

numbers = [5, 3, -2, 8]
i = 0
found_negative = False
while i < len(numbers) and not found_negative:
    if numbers[i] < 0:
        found_negative = True
    i += 1
print("Contains a negative:", found_negative)
