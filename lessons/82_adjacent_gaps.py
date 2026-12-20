"""Lesson 82: Measure the gap between neighboring values.

Start at the second value and subtract the previous one to get each adjacent gap.
"""

levels = [2, 5, 9, 10]
gaps = []
i = 1
while i < len(levels):
    gaps.append(levels[i] - levels[i - 1])
    i += 1
print("Gaps:", gaps)
