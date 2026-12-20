"""Lesson 74: Repeat remainders to find a common divisor.

The Euclidean method replaces the pair with the smaller number and the remainder until the remainder is zero.
"""

first = 48
second = 18
while second != 0:
    first, second = second, first % second
print("Greatest common divisor:", first)
