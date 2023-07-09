# generator function
def countdown(n):
    while n > 0:
        yield n
        n -= 1


for x in countdown(5):
    print(x)

# generator expression
squares = (x * x for x in range(10))
print(sum(squares))
