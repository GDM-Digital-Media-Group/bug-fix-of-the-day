scores = [90, 75, 60]

# 1. Loop over the list itself, not its positions.
for score in scores:
    print(score)

# 2. Need the position too? enumerate gives both, always in range.
for i, score in enumerate(scores):
    print(i, score)

# 3. Last item: negative index counts from the end.
print(scores[-1])

# 4. An empty list has no positions at all, not even [0] or [-1].
results = []
first = results[0] if results else None
print(first)
