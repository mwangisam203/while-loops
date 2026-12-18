"""Lesson 37: Put a reusable loop in a function.

The function returns a count, so callers can use the result later instead of only printing it.
"""

def count_above(values, limit):
    count = 0
    i = 0
    while i < len(values):
        if values[i] > limit:
            count += 1
        i += 1
    return count

scores = [4, 8, 6, 10]
print("Scores above 6:", count_above(scores, 6))
