"""Lesson 78: Process items until a queue is empty.

Remove the first item each turn. The queue gets shorter, so its empty check eventually ends the loop.
"""

queue = ["email", "report", "backup"]
while len(queue) > 0:
    job = queue.pop(0)
    print("Processing:", job)
