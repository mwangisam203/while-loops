"""Lesson 75: Count digits by removing the last one.

Integer division by ten removes one digit each turn. The special case makes zero count as one digit.
"""

number = 5082
digit_count = 0
if number == 0:
    digit_count = 1
else:
    while number > 0:
        digit_count += 1
        number //= 10
print("Digits:", digit_count)
