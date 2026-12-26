"""Test Durfee summation and root-of-unity residues in a splitting field."""
from math import comb, gcd, isqrt, lcm

P = 2521
assert all(P % j for j in range(2, isqrt(P) + 1))
G = next(g for g in range(2, P)
         if all(pow(g, (P-1)//r, P) != 1 for r in (2, 3, 5, 7)))
LIMIT = 120
assert (P-1) % lcm(*range(1, isqrt(LIMIT)+1)) == 0


def original(c):
    row = [1] + [0]*LIMIT
    for i in range(1, LIMIT+1):
        for j in range(i, LIMIT+1):
            row[j] = (row[j] - row[j-i]) % P
        for j in range(LIMIT, i-1, -1):
            row[j] = (row[j] + c*row[j-i]) % P
    return row


def ordinary(c, d, m):
    row = [1] + [0]*m
    for j in range(1, d+1):
        a = c if j == d else -c*c
        for b in range(m, j-1, -1):
            row[b] = (row[b] + a*row[b-j]) % P
        for b in range(j,m+1):
            row[b] = (row[b] + row[b-j]) % P
    return row


def multiply(a, b, s):
    return [sum(a[j]*b[i-j] for j in range(i+1)) % P for i in range(s)]


def germ(c, d, k, rho):
    s = d//k
    top = bottom = [1] + [0]*(s-1)
    for j in range(1, d+1):
        a = c if j == d else -c*c
        u = [pow(rho,j,P)*comb(j,i)*(-1)**i for i in range(s+1)]
        f = [(int(i == 0)+a*u[i]) % P for i in range(s)]
        h = [(int(i == 0)-u[i]) % P for i in range(s+1)]
        assert bool(h[0]) == bool(j % k)
        top = multiply(top, f, s)
        bottom = multiply(bottom, h if j % k else h[1:], s)
    result = []
    for i in range(s):
        val = top[i] - sum(result[j]*bottom[i-j] for j in range(i))
        result.append(val*pow(bottom[0], -1, P) % P)
    return result


def waves(c,d,m):
    row = [1]+[0]*m
    for k in range(1,d+1):
        for h in range(k):
            if gcd(h,k) != 1:
                continue
            rho = pow(G,h*((P-1)//k),P)
            a = germ(c,d,k,rho)
            for j in range(1,m+1):
                v = sum(x*comb(j+i,i) for i,x in enumerate(reversed(a)))
                row[j] = (row[j]+v*pow(rho,-j,P)) % P
    return row


if __name__ == '__main__':
    totals = 0
    for c in [-2,0,1,2,3,4,5,6,7,8,9,10]:
        a = [1]+[0]*LIMIT
        for d in range(1,isqrt(LIMIT)+1):
            m = (LIMIT-d*d)//2
            w = waves(c,d,m)
            assert w == ordinary(c,d,m)
            totals += len(w)
            for j,x in enumerate(w):
                v = d*d+2*j
                a[v] = (a[v]+(1-c)*(-1)**d*x) % P
        assert a == original(c)
    print('Prime',P,'primitive root',G)
    print('Durfee coefficients checked:',totals)
    print('Product coefficients checked:',12*(LIMIT+1))
