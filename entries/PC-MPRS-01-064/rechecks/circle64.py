"""Count separated carry columns at every cell of the endpoint arrangement."""
from math import gcd

def minimum(p, k):
    n = p**k
    u = [r for r in range(1, n) if gcd(r,p) == 1]
    points = [(10*r, 10*(10*r % n)) for r in u]
    mod = 10*n
    total = 0
    worst = len(u)
    for h in range(1, 10):
        length = h*n
        cuts = sorted({a for pair in points for a in pair}
                      |{(a-length)%mod for pair in points for a in pair})
        for j, a in enumerate(cuts):
            b = cuts[j+1] if j+1 < len(cuts) else cuts[0]+mod
            for x in [2*a, a+b]:
                hit = 0
                for s,t in points:
                    ds = (2*s-x)%(2*mod)
                    dt = (2*t-x)%(2*mod)
                    if ds in (0,2*length) or dt in (0,2*length):
                        continue
                    hit += (ds < 2*length) != (dt < 2*length)
                total += 1
                worst = min(worst,hit)
                assert 50*hit >= h*(10-h)*len(u) - 2200
    return n, len(u), worst, total

for p, stop in [(2, 9), (5, 4)]:
    for k in range(1, stop+1):
        print(p,k,*minimum(p,k))
