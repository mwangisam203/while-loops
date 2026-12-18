"""Lesson 27: Avoid skipping items when removing.

After `pop`, the next item shifts into the current index. Keep the index still after a removal; advance it only when an item stays.
"""

numbers = [2, 3, 4, 5, 6]
i = 0
while i < len(numbers):
    if numbers[i] % 2 == 0:
        numbers.pop(i)
    else:
        i += 1
print("Odd numbers:", numbers)
