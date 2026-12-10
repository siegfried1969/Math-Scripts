import math

def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for divisor in range(2, math.isqrt(n) + 1):   # only up to the square root
        if n % divisor == 0:
            return False
    return True

primes = [n for n in range(0, 10001) if is_prime(n)]
print(primes)
print("Count:", len(primes))