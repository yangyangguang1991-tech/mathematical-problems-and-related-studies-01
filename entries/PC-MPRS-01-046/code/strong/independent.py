"""Second, independent certificate for multiples of 3, with N <= 10**12.

Run with Python 3.10+ and no external packages. No input files are needed.
All modular powers and bounds use integer arithmetic. Repeated prime factors
are ruled out by a finite Wieferich check. For the last prime we only choose
one prime divisor of its odd order part, not the complete order.
"""

from collections import Counter
from math import gcd, isqrt, lcm

LIMIT = 10**12
BOUND = isqrt(LIMIT // 3)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def linear_sieve(n):
    least = [0] * (n + 1)
    primes = []
    for a in range(2, n + 1):
        if not least[a]:
            least[a] = a
            primes.append(a)
        for p in primes:
            if p > least[a] or a * p > n:
                break
            least[p * a] = p
    return least, primes


SPF, PRIMES = linear_sieve(BOUND)


def prime_test(n):
    require(1 < n <= LIMIT // 3, "trial division range")
    if n <= BOUND:
        return SPF[n] == n
    for p in PRIMES:
        if p*p > n:
            break
        if n % p == 0:
            return False
    return True


def oddpart(n):
    while n % 2 == 0:
        n //= 2
    return n


def small_divisors(n):
    # n <= BOUND and already stripped of its 2- and 3-parts.
    vals = [1]
    while n != 1:
        p = SPF[n]
        step = 1
        count = len(vals)
        while n % p == 0:
            step *= p
            n //= p
            vals.extend(step * vals[i] for i in range(count))
    return sorted(vals)


def large_prime_divisors(n):
    # n is the odd part of m-1. Since 3 divides m, 3 does not divide n.
    require(n <= LIMIT // 3 and gcd(n, 6) == 1, "factorization range")
    for p in PRIMES:
        if p*p > n:
            break
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
    if n != 1:
        yield n


def half_order(p):
    # A prime divisor must have order 2d, with d odd and coprime to 3.
    s = oddpart(p - 1)
    while s % 3 == 0:
        s //= 3
    if pow(2, s, p) != p - 1:
        return None
    return next(d for d in small_divisors(s) if pow(2, d, p) == p - 1)


def strong_base_two(n):
    # Full strong test, kept separate from the special assumption 3 | n.
    u = n - 1
    s = 0
    while u % 2 == 0:
        s += 1
        u //= 2
    a = pow(2, u, n)
    if a == 1:
        return True
    for _ in range(s):
        if a == n - 1:
            return True
        a = a*a % n
    return False


def oeis_check(n):
    k = (n - 1) // 2
    return (
        pow(2, 2*k, n),
        (-pow(2, k, n)) % n,
        (4 * (n - n//4) - 2) % n,
        ((1 + 2 * (n//4)) * pow(2, k+1, n)) % n,
    )


def main():
    data = []
    wieferich = []
    for p in PRIMES[1:]:
        d = half_order(p)
        if pow(2, p-1, p*p) == 1:
            wieferich.append((p, d))
            require(d is None, "an eligible repeated prime needs separate treatment")
        if d is not None:
            data.append((p, d))
    print("inclusive bound, small-prime ceiling", LIMIT, BOUND)
    print("primes through ceiling", len(PRIMES))
    print("Wieferich primes and admissible half orders", wieferich)
    print("eligible primes including 3", len(data))
    require(data[0] == (3, 1), "initial factor")
    stats = Counter()
    found = set()
    # Entry stores m, the lcm of the d_p (not 2d_p), the next available
    # small-prime index, and the exact increasing list of primes of m.
    stack = [(3, 1, 1, (3,))]
    while stack:
        m, e, start, factors = stack.pop()
        stats["prefixes"] += 1
        stats["max_prefix"] = max(m, stats["max_prefix"])
        last = factors[-1]
        cap = LIMIT // m
        # The largest prime q is > last. Every possible odd order part d_q
        # has some prime divisor r | m-1, since d_q = 1 would force q = 3.
        odd_m = oddpart(m-1)
        for r in large_prime_divisors(odd_m):
            stats["prime_divisor_branches"] += 1
            # Put q = 1+2rj. As e is odd, e | mq-1 is equivalent to
            # (2rm/g)j = (1-m)/g (mod e/g), where g = gcd(e,r).
            g = gcd(e, r)
            period = e // g
            first_j = (last - 1) // (2*r) + 1
            if period > 1:
                residue = ((1-m)//g) * pow(2*m*(r//g), -1, period) % period
                first_j += (residue - first_j) % period
            first = 1 + 2*r*first_j
            if first > cap:
                continue
            step = 2*r*period
            stats["progression_terms"] += (cap-first)//step + 1
            for q in range(first, cap+1, step):
                # 2**d_q is -1 modulo q. The following common odd part
                # is an odd multiple of d_q at every genuine solution.
                dstar = gcd(odd_m, q-1)
                if dstar < 40 and (1 << dstar) + 1 < q:
                    continue
                if pow(2, dstar, q) != q-1:
                    continue
                stats["passed_local"] += 1
                if not prime_test(q):
                    continue
                stats["prime_tails"] += 1
                n = m * q
                if strong_base_two(n):
                    found.add((n, factors + (q,)))
        # Strictly increasing factors because the finite check excluded p^2.
        for j in range(start, len(data)):
            p, d = data[j]
            if p*p >= cap:
                break
            new_e = lcm(e, d)
            if gcd(m*p, new_e) == 1:
                stack.append((m*p, new_e, j+1, factors+(p,)))
    for key in sorted(stats):
        print(key, stats[key])
    exceptional = []
    for n, factors in sorted(found):
        checks = oeis_check(n)
        remainder = (pow(2, (n-1)//2, 3*n) + 1) % (3*n)
        print("N", n, "prime factors", factors, "mod 8", n%8,
              "four residues", checks, "remainder mod 3N", remainder)
        if checks == (1, 1, 1, 1) and remainder:
            exceptional.append(n)
    print("all strong multiples of three", sorted(n for n, _ in found))
    print("A294912 exceptions", exceptional)


if __name__ == "__main__":
    main()
