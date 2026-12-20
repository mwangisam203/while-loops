"""Lesson 76: Build a number from its last digits.

Take the last digit with `% 10`, append it to the reversed value, then remove it from the original number.
"""

number = 407
reversed_number = 0
while number > 0:
    last_digit = number % 10
    reversed_number = reversed_number * 10 + last_digit
    number //= 10
print("Reversed:", reversed_number)
