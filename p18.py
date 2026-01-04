
from functools import lru_cache

@lru_cache
def fib(n:int)->int:
    if n <= 1:
        return n
    else:
        return fib(n - 1) + fib(n - 2)

for i in range(0,10):
    print(f"{i} -> {fib(i):,}")


if hasattr(fib,'cache_info'):
    print(fib.cache_info())  # Display cache statistics
