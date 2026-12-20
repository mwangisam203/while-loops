"""Lesson 64: Check whether any item passes.

Stop checking after the first word longer than five characters. The flag records whether one was found.
"""

words = ["sun", "cloud", "raincoat", "wind"]
i = 0
found_long_word = False
while i < len(words) and not found_long_word:
    if len(words[i]) > 5:
        found_long_word = True
    i += 1
print("Found a long word:", found_long_word)
