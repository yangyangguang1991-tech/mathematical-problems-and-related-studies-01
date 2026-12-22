"""Exact tests of the common lemma on three partition products."""
from math import comb, isqrt


def euler(d, N):
    terms = [(0, 1)]
    for j in range(1, isqrt(N) + 2):
        for i in (j, -j):
            t = d * i * (3*i-1)//2
            if t <= N:
                terms.append((t, (-1)**j))
    return sorted(terms)


def series(d, N):
    R = 4 if d == 8 else 2
    num, den = euler(R,N), euler(1,N)[1:]
    a = [1]+[0]*N
    for _ in range(2 if d == 12 else 1):
        b = [0]*(N+1)
        for t,w in num:
            for i in range(t,N+1):
                b[i] += w*a[i-t]
        for i in range(1,N+1):
            for t,w in den:
                if t>i:
                    break
                b[i] -= w*b[i-t]
        a = b
    return a


def v(x):
    return (x & -x).bit_length()-1 if x else 10**6


def initial(a,p,d):
    # Build B^j, without logarithmic derivatives.
    z = [1]+[0]*(p//d)
    col = {}
    for j in range(1,p+1):
        z = [sum(a[i-t]*z[t] for t in range(i+1)) for i in range(len(z))]
        if (p-j)%d==0:
            col[j] = z[(p-j)//d]
    return min((j-1)//(2 if d==24 else 1)+v(x) for j,x in col.items())


def test(d, N):
    a = series(d,N)
    assert a[:4] == {8:[1,1,2,3],12:[1,2,3,6],24:[1,1,1,2]}[d]
    def c(m):
        return a[(m-1)//d] if m>0 and m%d==1 else 0
    totals = [0]*3
    for p in range(5,104):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        if d==24 and p%24!=5:
            continue
        k = initial(a,p,d)
        Dp = -1 if d==24 else 1
        top = d*N+1
        for m in range(p%d, top//p+1, d):
            assert v(p*c(p*m)+(Dp*c(m//p) if m%p==0 else 0))>=k
            totals[0] += 1
        L = 1
        while p**(2*L-1)<=top:
            h = p**(2*L-1)
            K = k+v(L)
            M = 2**K
            scalar = pow(-Dp*pow(p,-1,M),L,M)*(1-comb(L,2)*(1+Dp*p*c(p*p)))
            for m in range(1,top//(h*p)+1,d):
                assert (c(h*p*m)-scalar*c(m))%M==0
                totals[1] += 1
            for u in range(p%d,top//h+1,d):
                if u%p:
                    y = c(h*u)
                    assert v(y)>=K
                    if p==5 and d==12 and u%24==17:
                        assert v(y)>K
                    totals[2] += 1
            if p==5 and d==12 and L>=2 and not (L & (L-1)) and h*p<=top:
                assert v(c(h*p)-1-12*L)==K
            L += 1
    print("d",d,"N",N,"base, scalar, vanishing tests",*totals)


if __name__ == "__main__":
    for d in (8,12,24):
        test(d,9000)
