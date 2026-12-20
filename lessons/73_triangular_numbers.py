"""Lesson 73: Build a sequence from a running total.

Add the next counting number to the total each turn. The totals form the triangular-number sequence.
"""

number = 1
total = 0
while number <= 5:
    total += number
    print(total)
    number += 1
