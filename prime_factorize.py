#!/usr/bin/env python3
"""prime_factorize - Prime factorization with Pollard rho."""
import argparse, math, random
from collections import Counter

def is_prime_miller(n, k=10):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0: return False
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else: return False
    return True

def pollard_rho(n):
    if n % 2 == 0: return 2
    x = random.randint(2, n - 1); y = x; c = random.randint(1, n - 1); d = 1
    while d == 1:
        x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n
        d = math.gcd(abs(x - y), n)
    return d if d != n else None

def factorize(n):
    if n <= 1: return []
    if is_prime_miller(n): return [n]
    while True:
        d = pollard_rho(n)
        if d and d != n: return factorize(d) + factorize(n // d)

def main():
    p = argparse.ArgumentParser(description="Prime factorization")
    p.add_argument("numbers", nargs="+", type=int)
    p.add_argument("-v", "--verbose", action="store_true")
    args = p.parse_args()
    for n in args.numbers:
        factors = sorted(factorize(n))
        counts = Counter(factors)
        parts = [f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(counts.items())]
        print(f"{n} = {' x '.join(parts)}")
        if args.verbose:
            print(f"  Factors: {factors}")
            print(f"  Divisors: {sorted(set(d for d in range(1, n+1) if n % d == 0))}" if n < 10**6 else "")

if __name__ == "__main__":
    main()
