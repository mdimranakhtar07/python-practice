# squares of evens
print([x * x for x in range(10) if x % 2 == 0])

# flatten matrix
m = [[1, 2], [3, 4], [5, 6]]
print([x for row in m for x in row])

# dict comprehension
print({x: x * x for x in range(5)})

# set comprehension
print({c for c in "mississippi"})
