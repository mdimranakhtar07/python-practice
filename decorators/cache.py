from functools import lru_cache
import time


@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


t0 = time.perf_counter()
print(fib(100))
print(f"took {time.perf_counter() - t0:.6f}s")
