import time
from functools import wraps


def timed(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        out = fn(*args, **kwargs)
        print(f"{fn.__name__} took {time.perf_counter() - t0:.4f}s")
        return out

    return wrapper


@timed
def slow_sum(n):
    return sum(i * i for i in range(n))


slow_sum(10_000_000)
