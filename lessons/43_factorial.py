"""Lesson 43: Multiply an accumulator to build a factorial.

Start the product at one, then multiply by each number from one through five.
"""

number = 1
product = 1
while number <= 5:
    product *= number
    number += 1
print("5 factorial:", product)
