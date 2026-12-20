"""Lesson 62: Stop when a marker word appears.

The index check keeps the loop safe if the marker is missing. The second condition stops at the marker.
"""

words = ["start", "walk", "turn", "stop", "home"]
i = 0
while i < len(words) and words[i] != "stop":
    print(words[i])
    i += 1
