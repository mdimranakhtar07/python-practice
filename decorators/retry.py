import time
import random
from functools import wraps


def retry(tries=3, delay=0.1):
    def deco(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, tries + 1):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    if attempt == tries:
                        raise
                    print(f"attempt {attempt} failed: {e}")
                    time.sleep(delay)
        return wrapper
    return deco


@retry(tries=5)
def flaky():
    if random.random() < 0.7:
        raise RuntimeError("boom")
    return "ok"


print(flaky())
