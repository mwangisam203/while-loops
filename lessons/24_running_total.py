"""Lesson 24: Build a running total.

Keep the total separate from the current number. Add each number before moving to the next one.
"""

number = 1
total = 0
while number <= 4:
    total += number
    number += 1
print("Sum:", total)
