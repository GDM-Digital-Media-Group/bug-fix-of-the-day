# Reproduces the bug: asks a 3-item list for position 3.
scores = [90, 75, 60]
print(scores[0])  # works: 90
print(scores[3])  # IndexError: list index out of range
