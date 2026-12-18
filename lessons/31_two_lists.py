"""Lesson 31: Walk through two lists together.

Use one index for both lists and stop at the shorter length. The length check prevents an index error.
"""

names = ["Ari", "Bo", "Cy"]
colors = ["red", "blue"]
i = 0
while i < len(names) and i < len(colors):
    print(names[i], "likes", colors[i])
    i += 1
