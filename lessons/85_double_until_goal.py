"""Lesson 85: Grow a value until it reaches a goal.

Doubling makes the value grow quickly. Keep the goal in the condition so the loop stops once it is reached or passed.
"""

value = 1
goal = 30
while value < goal:
    print(value)
    value *= 2
print("Reached or passed the goal:", value)
