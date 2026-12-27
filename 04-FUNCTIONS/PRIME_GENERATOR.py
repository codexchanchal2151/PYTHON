def is_prime(num: int) -> bool:
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= num:
        if num % divisor == 0:
            return False
        divisor += 2
    return True


def prime_generator(limit: int):
    for number in range(2, limit + 1):
        if is_prime(number):
            yield number


if __name__ == "__main__":
    upper = int(input("Generate primes up to: "))
    primes = list(prime_generator(upper))
    print("Primes:", primes)
