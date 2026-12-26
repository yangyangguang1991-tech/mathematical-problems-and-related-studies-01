"""Test the sharper threshold of Appendix C without using its seed construction."""
from itertools import combinations
if not __debug__:
    raise SystemExit('Use ordinary Python without -O.')
count = improved = phases = 0
for b in range(1,10):
    for k in range(1,b+1):
        for J in combinations(range(1,b+1),k):
            gaps = [j-i for i,j in zip((-1,)+J,J)]
            H = max(gaps)
            for m in range(b+H+max(b,H)+2,3*b+6):
                L = m+1
                C = set(range(m))-set(J)
                S = C|{t+m*h for t,h in zip(J,gaps)}
                assert len(S)==m and {x%m for x in S}==set(range(m))
                assert {x%L for x in S}==set(range(L))-{J[-1]}
                assert set(range(m)) <= {x-y for x in C for y in C}
                w = max(S)
                e = w+1-m
                if b==2 and J==(1,2) and m==8:
                    assert S=={0,3,4,5,6,7,10,17}
                count += 1
                improved += int(m < 3*b+4)
                possible = {m*i-j for i in S for j in S}
                for beta in range(L):
                    assert all(z*L-beta in possible for z in range(b+1,m-max(b,H)))
                    phases += 1
                n = m-max(b,H)-b-1
                assert m*n-e>=m
                while n<e+H:
                    t = (m*n-e+m*(m-b-2))//L
                    assert t>n
                    n=t
                for K in [m,m*m,m**3]:
                    Q = K*e//m+H
                    full = (K-1)*w-1
                    assert m*Q-e>=K*e and full>=Q
                    assert (m*full-e)//L>=K*e+H
                    assert full//L>=Q
                    assert (m*full-e+K*w)//L>=full
                    assert (m*(full-1)-e+K*w)//L>=full
                # x=x0+t, use x0 modulo L**2. Clearing g is legitimate since gcd(g,L)=1.
                bad = set(range(L))-C
                assert 2*len(bad) < m-1
print("Digit sets with multiplier, sharper cases, seed phases",count,improved,phases)

# Exhaust the endpoint classes on the threshold for b up to four.
targets = 0
for b in range(1,5):
    for k in range(1,b+1):
        for J in combinations(range(1,b+1),k):
            H = max(j-i for i,j in zip((-1,)+J,J))
            m = b+H+max(b,H)+2
            C = set(range(m))-set(J)
            L = m+1
            # x=i+L*y and j=i+m*y mod L, so y=i-j mod L.
            reachable = {(i+L*(i-j))%(L*L) for i in C for j in C}
            assert len(reachable)==len(C)**2
            for x in range(L*L):
                assert any((x+t)%(L*L) in reachable for t in range(m-1))
                targets += 1
print("Endpoint input classes",targets)
