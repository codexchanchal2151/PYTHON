from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_memo(n: int) -> int:
  if n<0:
    raise ValueError("n must be non-negative")
    if n in (0, 1):
        return n
    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)


def fibonacci_series(count: int) -> list[int]:
    return [fibonacci_memo(i) for i in range(count)]


if __name__ == "__main__":
    terms = int(input("How many Fibonacci terms? "))
    print(fibonacci_series(terms))
