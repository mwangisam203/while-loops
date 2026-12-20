"""Lesson 57: Add only values that match a condition.

Use the remainder operator to identify odd numbers, and add only those values to the total.
"""

number = 1
odd_total = 0
while number <= 7:
    if number % 2 == 1:
        odd_total += number
    number += 1
print("Odd total:", odd_total)
