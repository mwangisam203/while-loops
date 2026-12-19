"""Lesson 51: Process one digit at a time.

The remainder gives the last digit. Integer division removes that digit so the loop can continue.
"""

number = 583
digit_sum = 0
while number > 0:
    digit_sum += number % 10
    number //= 10
print("Digit sum:", digit_sum)
