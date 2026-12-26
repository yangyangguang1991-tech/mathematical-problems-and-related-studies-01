"""Compare signed products, every small truncation error, and residue frequencies."""
from math import comb, isqrt
from itertools import product
from collections import Counter

def signed(limit):
    d = (isqrt(8*limit+1)-1)//2
    a = [[0]*(limit+1) for _ in range(1+d)]
    a[0][0] = 1
    for j in range(1, limit+1):
        for k in range(min(j,d),0,-1):
            for m in range(1,limit//j+1,2):
                sign = 1 if m % 4 == 1 else -1
                for n in range(m*j, limit+1):
                    a[k][n] += sign*a[k-1][n-m*j]
    return a

def trunc(limit):
    a = signed(limit)
    p = [1]+[0]*limit
    for size in range(1,limit+1):
        if size % 4 != 2:
            for n in range(size,limit+1):
                p[n] += p[n-size]
    total = 0
    for k in range(len(a)):
        F = [0]*(limit+1)
        for N in range(1,len(a)+3):
            h = k+N
            start = h*(h-1)//2
            sign = 1 if N % 4 in (0,1) else -1
            weight = comb(k+(N-1)//2,k)
            for n in range(start,limit+1):
                F[n] += sign*weight*p[n-start]
            J = (N+1)//2
            rhs = [0]*(limit+1)
            for s in range(J,(len(a)-1-k)//2+1):
                w,rem = divmod(J*comb(k+J,k)*comb(k+2*s,s-J),s)
                assert rem == 0 and w > 0
                for n,v in enumerate(a[k+2*s]):
                    rhs[n] += w*v
            threshold = h*(h+1)//2
            if N % 2:
                for n in range(threshold,limit+1):
                    rhs[n] += weight*p[n-threshold]
            for n in range(limit+1):
                assert (F[n]-a[k][n])*(-1)**(J-1) == rhs[n]
                assert rhs[n] > 0 if n >= threshold else rhs[n] == 0
                total += 1
            if k == 2 and N == 4:
                assert F[21:25] == [2,-3,0,1]
    return total

def profile():
    N = 100000
    sigma = [0]*(N+1)
    lam = [0]*(N+1)
    for d in range(1,N+1,2):
        char = 1 if d%4 == 1 else -1
        for n in range(d,N+1,d):
            sigma[n] += d
            lam[n] += char
    totals = [0]*4
    values = signed(100)[2]
    for n in range(1,N+1):
        g = 1 if n%2 else 2*(n & -n)-3
        a, rem = divmod(g*sigma[n]-lam[n],4)
        assert rem == 0 and a >= 0
        if n <= 100:
            assert a == values[n]
        totals[n%4] += a
    assert totals == [578308495,385511405,192759896,385543791]
    for k in range(1,4):
        j = k+k%2
        cnt = Counter((sum(q*q for q in z[:j])-sum(q*q for q in z[j:]))%4
                      for z in product(range(4),repeat=2*k))
        print("k",k,"modulo four", [cnt[t] for t in range(4)])
    return totals

if __name__ == "__main__":
    print("signed comparisons",trunc(150))
    print("two-block totals",profile())
