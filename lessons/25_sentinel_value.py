"""Lesson 25: Stop at a sentinel value.

A sentinel is a special value that means there is no more data. Here, `None` marks the end of the scores.
"""

scores = [8, 10, 7, None, 9]
i = 0
while scores[i] is not None:
    print("Score:", scores[i])
    i += 1
