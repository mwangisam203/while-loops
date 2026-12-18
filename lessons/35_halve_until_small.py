"""Lesson 35: Repeat a calculation until it reaches a limit.

Integer division by two makes the value smaller each turn. The loop stops when it is less than two.
"""

value = 40
while value >= 2:
    print(value)
    value //= 2
