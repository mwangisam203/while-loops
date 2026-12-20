"""Lesson 69: Create labels while building a list.

Use the current index to make a label, append it, and then move to the next index.
"""

labels = []
i = 1
while i <= 3:
    labels.append("task-" + str(i))
    i += 1
print(labels)
