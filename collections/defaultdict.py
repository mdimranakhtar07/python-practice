from collections import defaultdict

# group words by first letter
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = defaultdict(list)
for w in words:
    by_letter[w[0]].append(w)

for k, v in by_letter.items():
    print(k, v)
