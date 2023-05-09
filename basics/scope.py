x = 1

def outer():
    x = 2
    def inner():
        nonlocal x
        x = 3
    inner()
    print("outer x:", x)  # 3

outer()
print("global x:", x)  # 1
