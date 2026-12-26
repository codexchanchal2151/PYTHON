import time 
from functools import wraps

def timer(func);
@wraps(func)
def wrapper(*args,**kwargs):
  start = time.perf_counter()
  result = func(*args, **kwargs)
  elapsed = time.perf_counter() - start
  print (f"{func.__name__}took {elapsed:.6f} seconds")
  return result 
return wrapper 

@timer 
def compute_sum(n: int) -> int:
  return sum(range(1, n+1))

if __name__ == "__main__":
  limit = int(input("Enter N:"))
  total = computer_sum(limit)
  print("sum:",total)
