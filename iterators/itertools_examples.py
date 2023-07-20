from itertools import chain, groupby, combinations, accumulate

print(list(chain([1, 2], [3, 4])))
print(list(combinations("abcd", 2)))
print(list(accumulate([1, 2, 3, 4])))

# groupby requires sorted input
data = [("a", 1), ("a", 2), ("b", 3), ("b", 4)]
for key, group in groupby(data, key=lambda x: x[0]):
    print(key, list(group))
