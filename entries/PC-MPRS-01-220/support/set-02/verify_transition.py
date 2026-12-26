"""Replay the exact first window and two-block boundary examples. Standard Python."""
from math import comb, isqrt


def triangular(n):
    return n*(n+1)//2


def pod(bound):
    result = [1]+[0]*bound
    for size in range(1,bound+1):
        if size % 4 != 2:
            for j in range(size,bound+1):
                result[j] += result[j-size]
    return result


def exact_sum(p, k, n, cutoff):
    total = 0
    for j in range(cutoff):
        power = triangular(k+j)
        if power > n:
            break
        term = comb(k+j//2,k)*p[n-power]
        total += term if j % 4 in (0,3) else -term
    return total


def two_blocks(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    sigma = chi = 0
    for divisor in range(1,isqrt(n)+1):
        if n % divisor == 0:
            other = n//divisor
            sigma += divisor
            chi += 1 if divisor % 4 == 1 else -1
            if other != divisor:
                sigma += other
                chi += 1 if other % 4 == 1 else -1
    numerator = (1 if v == 0 else 2**(v+1)-3)*sigma-chi
    assert numerator % 4 == 0
    return numerator//4


def verify():
    p = pod(2400)
    comparisons = 0
    for k in range(8):
        for nterms in (3,4,7,8,15,16,31,32,55,56):
            h = k+nterms
            weight = comb(k+nterms//2,k)
            for t in range(h+1):
                n = triangular(h)+t
                full = two_blocks(n) if k == 2 else exact_sum(p,k,n,isqrt(2*n)+2)
                assert exact_sum(p,k,n,nterms) == full - weight*p[t]
                comparisons += 1
    print(f"Exact omitted-term window: {comparisons} coefficients, k=0..7.")
    best = {}
    for nterms in range(3,2001):
        residue = nterms % 4
        if residue not in (0,3):
            continue
        h = nterms+2
        n0 = triangular(h)
        coefficient = comb(2+nterms//2,2)
        for t in range(min(h,25)+1):
            if two_blocks(n0+t) < coefficient*p[t]:
                break
        else:
            raise AssertionError("Extend the search window to locate the first negative.")
        if residue not in best or t > best[residue][0]:
            best[residue] = (t,nterms,n0)
    for residue,(delay,nterms,n0) in sorted(best.items()):
        print(f"k=2, N<=2000, N mod 4={residue}: longest first-negative delay "
              f"{delay}, attained for N={nterms}, first negative degree {n0+delay}.")


if __name__ == "__main__":
    verify()
