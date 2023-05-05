def f(*args, **kwargs):
    print("positional:", args)
    print("keyword:", kwargs)


f(1, 2, 3, a=1, b=2)
