"""Finite tests for shifted differences. Use Python 3.11+ without -O."""
from functools import cache
from math import comb


@cache
def table(n):
    # Original positive sums, without the Vandermonde transformation.
    outer = [comb(n-1,k)**2*comb(n-1+k,k)**2 for k in range(n)]
    def row(m):
        u = [comb(m,j)**2 for j in range(n)]
        v = [comb(m+j,j) for j in range(n)]
        return [sum(u[j]*v[k-j] for j in range(k+1)) for k in range(n)]
    b = row(n-1)
    a = row(n-2) if n>=2 else [1]
    return (sum(x*y for x,y in zip(outer,a)),
            sum(x*y for x,y in zip(outer,b)),
            sum(k*x*y for k,(x,y) in enumerate(zip(outer,b))),a,b)


def direct_a(m, modulus):
    """Evaluate A(m) modulo modulus by the defining positive sums."""
    if m == 0:
        return 1
    outer, left, right = [], [], []
    x = y = z = w = 1
    for k in range(m + 1):
        # C(m,k), C(m+k,k), C(m-1,k), C(m-1+k,k), in that order.
        outer.append((x*y)**2 % modulus)
        left.append(z*z % modulus)
        right.append(w % modulus)
        x = x*(m-k)//(k+1)
        y = y*(m+k+1)//(k+1)
        z = z*(m-1-k)//(k+1)
        w = w*(m+k)//(k+1)
    answer = 0
    for k, f in enumerate(outer):
        if f:
            answer += f*sum(left[i]*right[k-i] for i in range(k+1))
    return answer % modulus


def high_product(m, p, values):
    product = 1
    while m:
        m, d = divmod(m, p)
        product = product*values[d] % p
    return product


def digit_test(p):
    a = [table(d+1)[0] % p for d in range(p)]
    b = [table(d+1)[1] % p for d in range(p)]
    w = [table(d+1)[2] % p for d in range(p)]
    first = second = 0
    for n in range(1, p*p+1):
        m = n-1
        assert table(n)[1] % p == high_product(m, p, b)
        assert table(n)[2] % p == w[m % p]*high_product(m//p, p, b) % p
        while m and m % p == 0:
            m //= p
        d = m % p
        prediction = (b[d]-a[d])*high_product(m//p, p, b) % p
        observed = (direct_a(n*p-1, p) - table(n)[0]) % p
        assert observed == prediction
        first += int(observed != 0)

        u, modulus = n, p*p
        while u % p == 0:
            u //= p
            modulus *= p
        m = u-1
        digit = w[m % p]*high_product(m//p, p, b) % p
        difference = direct_a(n*p*p-1, modulus) - direct_a(n*p-1, modulus)
        assert (difference+2*(modulus//p)*digit) % modulus == 0
        second += int(difference % modulus != 0)
    L = sum(x != 0 for x in b)
    U = sum(x != 0 for x in w[:-1])
    V = sum(a[d] != b[d] for d in range(1, p))
    assert (first, second) == (V*(1+L), U*(1+L))
    print(f'p={p}: B={b}, W={w[:-1]}, V={V}, U={U}, L={L}')
    print(f'Counts through {p*p}: {first} at height one, {second} at height two.')


def main():
    counts = [0,0,0,0,0]
    assert table(10)[0] == 1396511202452212733
    for p in [2,3,5,7,11,13,17,19]:
        for n in range(1,9):
            _,B,W,_,base = table(n)
            power = p
            while n*power <= 625:
                a,b,_,row,other = table(n*power)
                prev,comp,*_ = table(n*power//p)
                if power == p:
                    assert (a-B)%p == 0
                    counts[0] += 1
                if p != 2:
                    assert (b-comp)%power == 0
                    assert (a-b-2*power*W)%(p*power) == 0
                    for j in range(1,n):
                        assert (row[j*power]-other[j*power]-2*power*j*base[j])%(p*power)==0
                        counts[1] += 1
                    if power > p:
                        assert (a-prev+2*(power//p)*W)%power == 0
                        counts[2] += 1
                    if n == 2 and p >= 5:
                        assert (a-prev)%(power//p)==0 and (a-prev)%power
                        counts[3] += 1
                    unit, combined = n, power
                    while unit % p == 0:
                        unit //= p
                        combined *= p
                    if combined > p:
                        assert (a-prev+2*(combined//p)*table(unit)[2]) % combined == 0
                        counts[4] += 1
                power *= p
    print('First height, inner row, higher differences, exact orders, combined heights:', *counts)
    print('Exact-integer index cutoff: 624')
    print('First nonzero digit for n=2: 8 at height one and -24 thereafter, modulo p.')
    for p in (3, 5, 7):
        digit_test(p)


if __name__ == '__main__':
    main()
