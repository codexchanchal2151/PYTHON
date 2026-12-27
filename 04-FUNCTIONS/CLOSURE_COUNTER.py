def make_counter(start: int = 0, step: int = 1):
    current = start

    def counter() -> int:
        nonlocal current
        value = current
        current += step
        return value

    return counter


if __name__ == "__main__":
    start_val = int(input("Enter starting count: "))
    step_val = int(input("Enter step size: "))

    next_id = make_counter(start=start_val, step=step_val)
    for _ in range(5):
        print(next_id())
