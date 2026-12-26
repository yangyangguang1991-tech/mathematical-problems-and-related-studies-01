"""Direct coverage check for the proposed sets, avoiding generator tables."""
from math import isqrt


def verify(p):
    if p == 29:
        a = [1, 3, 5, 7, 9, 11, 14, 16, 19, 21, 23, 25, 27]
    else:
        a = [2, p-3, p-1] + list(range(5, p-5, 2))
    assert len(set(a)) == len(a) == (p-3)//2
    allowed = set(a)
    assert all(0 < x < p and p-x not in allowed and (x+1) % p not in allowed for x in a)
    prod = bytearray(p)
    sums = bytearray(p)
    left = right = p-1
    for x in a:
        if left:
            for y in a:
                z = x*y % p
                if not prod[z]:
                    prod[z] = 1
                    left -= 1
        if right:
            for y in a:
                z = (x+y) % p
                if not sums[z]:
                    sums[z] = 1
                    right -= 1
        if left == right == 0:
            break
    assert prod[0] == sums[0] == 0
    assert sum(prod) == sum(sums) == p-1, p


if __name__ == "__main__":
    primes = [v for v in range(23, 16384) if all(v % k for k in range(2, isqrt(v)+1))]
    assert len(primes) == 1892
    for p in primes:
        verify(p)
    print("Direct sums and products", len(primes), min(primes), max(primes))
