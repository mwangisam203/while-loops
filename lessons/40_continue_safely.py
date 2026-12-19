"""Lesson 40: Skip values without getting stuck.

Move the index forward before `continue`. Otherwise, a skipped value would be checked again forever.
"""

numbers = [1, 2, 3, 4, 5]
i = 0
while i < len(numbers):
    number = numbers[i]
    i += 1
    if number % 2 == 0:
        continue
    print("Odd:", number)
