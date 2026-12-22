"""Fifth-order recurrences with two roots. Use python-flint 0.8.0 and enable assertions."""
from itertools import combinations
from collections import Counter
from math import comb
from flint import fmpz_poly


X=fmpz_poly([0,1])
def determinant(I,d):
    # The columns are n^j (0 <= j < 5-d), n^j x^n (0 <= j < d).
    # Expand in the last d columns. A global sign is immaterial.
    assert len(I)==5
    h=sum(I[:d])
    cf=[0]*(1+sum(I[-d:])-h)
    for J in combinations(range(5),d):
        f=(-1)**sum(J)
        for i in range(5):
            for j in range(i):
                if (i in J)==(j in J):
                    f*=I[i]-I[j]
        cf[sum(I[i] for i in J)-h]+=f
    assert cf[0] and cf[-1]
    p=fmpz_poly(cf)
    divisor=(X-1)**(d*(5-d))
    p0,r=divmod(p,divisor)
    assert not r
    while p0.degree()>0 and not p0(-1):
        p0,r=divmod(p0,X+1)
        assert not r
    return p0

def run(B,d):
    stats=Counter()
    residual = Counter()
    unexpected = []
    for I in combinations(range(1,B-1),3):
        S=(0,)+I
        first={b:determinant(S+(b,),d) for b in range(S[-1]+1,B+1)}
        for a,b in combinations(first,2):
            stats['sets']+=1
            if first[a].degree()==0 or first[b].degree()==0:
                continue
            g=first[a].gcd(first[b])
            if g.degree()==0:
                continue
            stats['common']+=1
            T=S+(a,b)
            for j in range(4):
                g=g.gcd(determinant(T[:j]+T[j+1:],d))
                if g.degree()==0:
                    break
            if g.degree()==0:
                continue
            stats['full']+=1
            fac=g.factor()[1]
            f=tuple(sorted((int(w.is_cyclotomic()),e) for w,e in fac))
            if not all(t for t,e in f):
                unexpected.append((T,str(g)))
            residual[f]+=1
    assert not unexpected, unexpected[:2]
    assert stats['sets'] == comb(B,5)
    return (stats['sets'], stats['common'], stats['full'], len(residual))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    for d in (1,2):
        result = run(48,d)
        print("d", d, "sets, first two, all minors, distinct residuals", result, flush=True)
        assert result == ((1712304,5323,5323,11) if d == 1 else (1712304,132030,98504,27))
