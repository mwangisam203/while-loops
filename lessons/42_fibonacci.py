"""Lesson 42: Build values from the previous two.

Each new Fibonacci number is the sum of the previous two. Update both values together after printing.
"""

first = 0
second = 1
while first <= 20:
    print(first)
    first, second = second, first + second
