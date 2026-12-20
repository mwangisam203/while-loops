"""Lesson 70: Print one row of a multiplication table.

Keep the multiplier in a counter and multiply it by the chosen number each turn.
"""

base = 4
multiplier = 1
while multiplier <= 5:
    print(base, "x", multiplier, "=", base * multiplier)
    multiplier += 1
