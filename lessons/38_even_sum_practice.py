"""Lesson 38: Practice: sum the even numbers.

The counter visits each number from one to ten. Add a number only when its remainder after division by two is zero.
"""

number = 1
even_total = 0
while number <= 10:
    if number % 2 == 0:
        even_total += number
    number += 1
print("Sum of even numbers:", even_total)
