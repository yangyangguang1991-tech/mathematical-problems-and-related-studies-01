"""Finite part of the sharp thirteen-site bound for primitive nondeficient numbers."""
from itertools import combinations_with_replacement
from math import comb
from verify_patterns import decide


def minimum_bad_odd_sites(e):
    """Minimize the sum of the five necessary lower bounds under both mod-4 choices."""
    best = None
    checked = 0
    for allocation in combinations_with_replacement(range(10), e):
        counts = [0]*10
        for cell in allocation:
            counts[cell] += 1
        a, b = counts[:5], counts[5:]
        ha, hb = sum(a), sum(b)
        required = 0
        for c in range(5):
            if_a = 7-ha-b[c] if a[c] == 0 else 0
            if_b = 7-hb-a[c] if b[c] == 0 else 0
            required += max(0,if_a,if_b)
        best = required if best is None else min(best,required)
        checked += 1
    assert checked == comb(e+9,9)
    return best,checked


def main():
    table = [minimum_bad_odd_sites(e) for e in range(10)]
    required = [z for z,_ in table]
    actually_possible = [12,11,10,9,8,7,6,3,2,1]
    assert required == [35,34,24,23,15,14,8,7,3,2]
    assert all(a < b for a,b in zip(actually_possible,required))
    assert sum(k for _,k in table) == 92378
    s = (0,1,3,4,5,6,10,12,16,18,22,28,34)
    assert len(s) == 13 and max(s)-min(s)+1 == 35
    assert {i%6 for i in s} == {0,1,3,4,5}
    assert all(any((n+i)%6 == 0 or (n+i)%20 == 0 for i in s) for n in range(60))
    assert not decide((),s)["possible"]
    primitive = []
    for n in range(1,21):
        sigma = sum(d for d in range(1,n+1) if n%d == 0)
        if sigma >= 2*n and all(n%b for b in primitive):
            primitive.append(n)
    assert primitive == [6,20]
    for r,start in enumerate((1002,1001,226,225,1244,1243)):
        assert (-start)%6 == r
        for i in range(34):
            if i%6 != r:
                n = start+i
                assert sum(d for d in range(1,n+1) if n%d==0) < 2*n
    assert 2**34 - (2**6-1)**4 * (2**5-1)**2 == 2041273663
    print("All 92,378 allocations and six windows verified. The weak thresholds are 13 sites and 35 positions.")


if __name__ == "__main__":
    main()
