"""Compare two-path endpoint enumeration with the sorted chain. Signed tables included."""
from collections import Counter
from itertools import product
from math import gcd
from fractions import Fraction
if not __debug__:
    raise SystemExit('Use ordinary Python without -O.')

def direct(x,r,m,n):
    a = 0
    for _ in range(n):
        j = x%len(r)
        a += int(j!=0)
        x = ((m if j else 1)*x + r[j])//len(r)
    return x,a

def test(r,m,c,h):
    L = len(r)
    counts = Counter({(0,c):1})
    departures = 0
    checks = 0
    for n in range(1,h+1):
        new = Counter()
        departures *= L
        for (k,D),v in counts.items():
            for j in range(L):
                y = (m**k*j+D)%L
                s = k+int(y!=0)-int(j!=0)
                if s<0:
                    s,N = 1,r[j]-m*D
                else:
                    N = (m if y else 1)*D+r[y]-(m**s)*r[j]
                assert not N%L
                new[(s,N//L)] += v
                if k==0 and s:
                    departures += v
        counts = new
        assert sum(counts.values())==L**n
        comparison = Counter()
        for x in range(L**n):
            z,a = direct(x,r,m,n)
            w,b = direct(x+c,r,m,n)
            gap = abs(a-b)
            D = w-m**gap*z if b>=a else z-m**gap*w
            # At a tie the chain may have interchanged the labels.
            comparison[(gap,D if gap else abs(D))] += 1
        absolute = Counter()
        for (s,D),v in counts.items():
            absolute[(s,D if s else abs(D))] += v
        assert comparison==absolute
        assert sum(s*v for (s,D),v in counts.items())==departures
        checks += L**n
    return checks

tot = 0
for m,r,h in [(3,(0,1),10),(3,(0,-3),9),(2,(0,1,-1),7),(4,(0,2,1),6),
              (5,(0,-5,5),5),(3,(0,1,2,3),5),(2,(0,-2,1,-1,2),5),
              (2,(0,-2,3,1,-1,-3,2),4)]:
    L = len(r)
    assert gcd(L,m)==1 and m**(L-1)<L**L and all((v+m*i)%L==0 for i,v in enumerate(r))
    for c in range(-4,5):
        tot += test(r,m,c,h)
print("Prefix pairs checked",tot)

# Independently construct the extra test from ordinary branch representatives.
tables = blocked = exits = 0
for L,m in [(5,2),(7,2),(7,3),(8,3),(9,2)]:
    for signs in product((-1,0,1),repeat=L-3):
        r = (0,-m)+tuple((-m*i)%L+L*j for i,j in enumerate(signs,2))+(m,)
        R = max(map(abs,r))
        d = gcd((L-1)*r[1],*(v-r[1] for v in r[2:]))
        while gcd(d,L*m)>1:
            d //= gcd(d,L*m)
        C = Fraction((L+1)*R,L**2-m)
        tables += 1
        for u in range(d,R//m+1,d):
            if u<=C or u%L==0 or r[u%L]!=-m*u or r[-u%L]!=m*u:
                continue
            blocked += 1
            paths = 0
            for j in range(1,L):
                E = (r[m*j%L]-m*r[j])//L
                if not E:
                    continue
                z = 0
                while E%L==0:
                    z += 1
                    E //= L
                i = (-E*pow(m,-1,L))%L
                assert i and (E-r[i])%L==0
                v = (E-r[i])//L
                assert v%d==0 and abs(v)*L**2 <= (L+m+1)*R
                # Realize the residues 0,j, then z zeros, then i on the lower path.
                x,n = 0,0
                for a in [0,j]+[0]*z+[i]:
                    x = next(x+L**n*k for k in range(L) if direct(x+L**n*k,r,m,n)[0]%L==a)
                    n += 1
                X,a = direct(x,r,m,n)
                Y,b = direct(x+u,r,m,n)
                assert a==b and Y-X==v
                paths += 1
            assert paths
            exits += paths
assert blocked
print("Signed tables, blocked magnitudes and realized exits",tables,blocked,exits)
