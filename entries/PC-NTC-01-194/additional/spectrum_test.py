"""Finite checks for the fixed-trace jump spectrum, using exact rationals."""
from fractions import Fraction as R
from math import gcd, isqrt

LIMIT = 1000
MODULUS_LIMIT = 600


def roots_and_jumps(limit, bound):
    # For positive jumps c<=n-2. The separate loop computes local
    # admissibility, which imposes no such bound and may have c>n.
    jumps = [set((0,)) for _ in range(limit + 1)]
    allowed = [set() for _ in range(limit + 1)]
    for c in range(2, max(limit, bound) + 1):
        traces = set()
        for r in range(1, c):
            if gcd(r, c) != 1:
                continue
            h = pow(r, -1, c)
            if c <= bound:
                traces.add((r+h) % c)
            for n in range(c+r+h, limit+1, c):
                jumps[n].add((n-r-h)//c)
        for residue in traces:
            for n in range(residue, limit+1, c):
                allowed[n].add(c)
    return jumps, allowed


def divisors(value):
    for a in range(1, isqrt(value)+1):
        if value % a == 0:
            yield a
            if a*a != value:
                yield value//a


def matrix_jumps(n):
    row = [0] * (n+1)
    for a in range(1, n):
        for c in divisors(a*(n-a)-1):
            row[(a-1)//c] += 1
    return {m for m in range(n-2) if row[m] > row[m+1]}


def gaps(points):
    x = sorted(points)
    return [b-a for a, b in zip(x, x[1:])]


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def pairs(p, q):
    count = 0
    abc = sorted({p, q, p*p, p*q}
                 | {i for i in range(q+1, p*q) if is_prime(i)})
    compulsory = {p, q, p*q}
    optional = sorted(set(abc)-compulsory)
    delta = max(gaps([R(1,c) for c in abc]))
    predictions = {R(1,u)-R(1,v) for k,u in enumerate(abc)
                   for v in abc[k+1:] if (u==p and v==q or u>=q)
                   and R(1,u)-R(1,v)>=delta}
    observed = set()
    for bits in range(2 ** len(optional)):
        cs = compulsory | {c for j,c in enumerate(optional) if bits>>j & 1}
        observed.add(max(gaps([R(1,c) for c in cs])))
        count += 1
    assert predictions == observed, (p,q,predictions^observed)
    return count, len(observed)


def main():
    jumps, allowed = roots_and_jumps(LIMIT, MODULUS_LIMIT)
    checked, matrix_count = 0, 0
    low, high = (0,None), (0,None)
    for n in range(4, LIMIT+1):
        if n<=140:
            assert jumps[n] == matrix_jumps(n), n
            matrix_count += 1
        assert 1 in jumps[n]
        mods = sorted(allowed[n])
        assert len(mods)>=2, n
        vals = [R(1,c) for c in mods]
        gap=max(gaps(vals))
        assert gap > vals[-1], (n, 'tail did not certify the true maximum')
        k = max(gaps(jumps[n]), default=0)
        err = k - n*gap
        if err < low[0]: low=(err,n)
        if err > high[0]: high=(err,n)
        assert abs(err)<=R(2*n,n+2)
        p,q = mods[:2]
        if n%2==0:
            assert p==2 and (q==4 or is_prime(q))
            assert gap==R(1,2)-R(1,q)
        elif q>=2*p:
            assert is_prime(p) and (q==p*p or is_prime(q))
            assert gap==R(1,p)-R(1,q)
        else:
            assert is_prime(p) and is_prime(q)
            assert any((x*x-n*x+1)%(p*q)==0 for x in range(p*q))
            local = [c for c in mods if c<=p*q]
            for c in range(MODULUS_LIMIT+1,p*q+1):
                if (c in (p*p,p*q) or is_prime(c)) and any(
                    (x*x-n*x+1)%c==0 for x in range(c)):
                    local.append(c)
            assert gap==max(gaps([R(1,c) for c in local]))
        if n%2:
            assert gap.numerator%2==0 and gap.denominator%2==1
        checked+=1
    print('certified rows',checked,'ordinary matrices cross-checked',matrix_count)
    print('observed error extremes',low,high)
    for p,q in [(3,5),(5,7),(7,11),(7,13)]:
        if p*q>80: continue
        print('all masks (p,q), count, number of maxima',(p,q),pairs(p,q))


if __name__ == '__main__':
    main()
