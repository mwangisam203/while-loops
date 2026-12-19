"""Lesson 52: Practice: calculate an average.

Add each score and count how many scores there are. Divide only after the list has been processed.
"""

scores = [6, 8, 10]
total = 0
i = 0
while i < len(scores):
    total += scores[i]
    i += 1
average = total / len(scores)
print("Average:", average)
