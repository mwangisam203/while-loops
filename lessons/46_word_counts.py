"""Lesson 46: Count repeated values in a dictionary.

Use each word as a dictionary key. `get` starts a new word at zero before adding one.
"""

words = ["tea", "coffee", "tea"]
counts = {}
i = 0
while i < len(words):
    word = words[i]
    counts[word] = counts.get(word, 0) + 1
    i += 1
print(counts)
