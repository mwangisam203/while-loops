"""Lesson 68: Walk through dictionary keys by index.

Turn the keys into a list so a while-loop index can visit them. Each key then looks up its value.
"""

stock = {"pens": 4, "books": 2}
keys = list(stock.keys())
i = 0
while i < len(keys):
    key = keys[i]
    print(key, "in stock:", stock[key])
    i += 1
