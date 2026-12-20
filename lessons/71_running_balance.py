"""Lesson 71: Track a balance through changes.

Apply each change in order. A negative change takes money away, and a positive one adds money.
"""

changes = [10, -3, 5, -2]
balance = 0
i = 0
while i < len(changes):
    balance += changes[i]
    print("Balance:", balance)
    i += 1
