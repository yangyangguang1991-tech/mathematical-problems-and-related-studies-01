"""Enclose exp(Euler's constant) and test the two Beatty floor conventions."""
from fractions import Fraction as Q
from math import comb, gcd
import json

def euler_bound(n, m, degree=110, digits=45):
    # Euler--Maclaurin applied to H_N-H_n followed by N -> infinity.
    B = [Q(1)]
    for j in range(1, 2*m+1):
        B.append(-sum(comb(j+1,k)*B[k] for k in range(j)) / (j+1))
    assert B[1:5] == [Q(-1,2),Q(1,6),0,Q(-1,30)]
    series = [B[j]/(j*n**j) for j in range(2,2*m+1,2)]
    mid = sum(Q(1,j) for j in range(1,n+1))-Q(1,2*n)+sum(series)
    radius = abs(series[-1])
    a,b = mid-radius,mid+radius
    assert 0 < a < b < degree+2
    # Positive Taylor terms. The tail starting at degree+1 is at most geometric.
    u,v = Q(1),Q(1)
    lo,hi = u,v
    for j in range(1,degree+1):
        u,v = u*a/j,v*b/j
        lo += u
        hi += v
    hi += v*b/(degree+1)/(1-b/(degree+2))
    scale = 10**digits
    lower = (lo*scale)//n
    upper = -((-hi*scale)//n)
    assert upper-lower==1
    def dec(k):
        return str(k//scale)+'.'+str(k%scale).zfill(digits)
    return dict(n=n,m=m,degree=degree,places=digits,lower=dec(lower),upper=dec(upper))

def rational_pair(p, q):
    """Check two periods, including the repaired second sequence."""
    period = p + q
    end = 2*period
    upper = [j*period//q for j in range(1, end+1) if j*period//q <= end]
    lower = [j*period//p for j in range(1, end+1) if j*period//p <= end]
    corrected = [(j*period-1)//p for j in range(1, end+1)
                 if (j*period-1)//p <= end]
    assert sorted(upper+corrected) == list(range(1, end+1))
    counts = [0]*(end+1)
    for value in upper+lower:
        counts[value] += 1
    assert [i for i in range(1, end+1) if not counts[i]] == [period-1, end-1]
    assert [i for i in range(1, end+1) if counts[i] == 2] == [period, end]
    assert max(counts) == 2
    # alpha = q/(p+q). Evaluate both ceiling counts, including m=0.
    a = b = 0
    for m in range(end+1):
        if a < len(upper) and upper[a] == m:
            a += 1
        if b < len(lower) and lower[b] == m:
            b += 1
        assert a == ((m+1)*q-1)//period
        assert b == ((m+1)*p-1)//period
        assert a+b == m-int((m+1) % period == 0)
    return end


def check_enclosure():
    estimates = [euler_bound(n,m) for n,m in [(100,16), (128,15)]]
    left, right = estimates
    assert (left['lower'],left['upper']) == (right['lower'],right['upper'])
    lo, hi = Q(left['lower']), Q(left['upper'])
    slopes = [(1+lo, 1+hi), (1+1/hi, 1+1/lo)]
    data = []
    for lower, upper in slopes:
        terms = []
        for j in range(1, 101):
            term = (j*lower)//1
            assert term == (j*upper)//1
            terms.append(term)
        data.append(terms)
    assert data[1][6] == 10 and data[1][9] == 15
    assert [sum(v <= 14 for v in values) for values in data] == [5,9]
    assert sorted(v for values in data for v in values if v <= 100) == list(range(1,101))
    return estimates


def run():
    pairs = total = 0
    for p in range(1, 49):
        for q in range(1, 49):
            if gcd(p,q) == 1:
                total += rational_pair(p,q)
                pairs += 1
    return dict(e_gamma=check_enclosure(), reduced_pairs=pairs,
                positive_positions=total, covered_through=100)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(run(), indent=2))
