"""Lesson 63: Check that every value passes.

Assume the values pass, then change the result when one fails. The loop can stop as soon as the answer is known.
"""

values = [3, 0, 8, 2]
i = 0
all_nonnegative = True
while i < len(values) and all_nonnegative:
    if values[i] < 0:
        all_nonnegative = False
    i += 1
print("All nonnegative:", all_nonnegative)
