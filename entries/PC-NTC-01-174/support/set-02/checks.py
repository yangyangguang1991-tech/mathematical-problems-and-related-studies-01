"""Supplementary exact checks for Sections 6, 10, 13 and Appendix A2."""
from fractions import Fraction as Q
if not __debug__: raise SystemExit('Do not use -O')
# A2. Enumerate the normalized tables. A pair of degenerate classes
# separated by a unit would contradict the assertion.
n_tables=0
from itertools import product
from math import gcd
for L in (4,5):
    for m in range(2,L):
        if gcd(m,L)>1: continue
        for q in product(range(L),repeat=L-2):
            n_tables+=1
            z=[0,L-m]+[(-m*i)%L+L*t for i,t in enumerate(q,2)]
            for a in [m,m*m]:
                C=[h for h in range(L) if len({
                   (z[(a*i+h)%L]-a*z[i])%(L*L)
                   for i in range(1,L) if (a*i+h)%L})==1]
                assert all(gcd(x-y,L)>1 for x in C for y in C)
assert n_tables==391
print('A2: 391 tables x 2 levels passed')

# Section 6. All phases for the two-point seed and its exceptional images.
def step(S,b):
    return sorted({(3*x+9*i+b-j)//4 for x in S
                   for i,j in product(range(3),repeat=2)
                   if (3*x+9*i+b-j)%4==0})
def three(S,t):
    return {t,t+1,t+2}<=set(S)
for b in range(4):
    W=step([0,1],b)
    if b<2:
        assert any(three(W,t) for t in W)
    else:
        S=[x-W[0] for x in W]
        assert S==[[0,1,3,5],[0,2,4,5]][b-2]
        for c,t in enumerate([[2,0,3,3],[0,2,2,2]][b-2]):
            assert three(step(S,c),t)
print('6: exceptional seed passed')

# Section 10. The six-step block used at all larger levels.
E={0}
for h in range(6):
    E={2*x+3**h*i for x in E for i in (0,1)}
B=sorted(x for x in E if 140<=x<=525)
assert (B[0],B[-1],len(B),max(y-x for x,y in zip(B,B[1:])))==(140,525,48,19)
assert (Q(64,3)-19)*512>729

# Section 13. The two cosets of <3> modulo powers of two.
for nu,pair in enumerate([(3,5),(1,7),(3,5),(1,13),(3,21),(9,7)],3):
    r=2**nu
    for row,t in enumerate(pair):
        assert 0<t<r and t%8 in [(1,3),(5,7)][row]
        i=(t*pow(r,-1,3))%3
        assert i in (0,1) and (2*t+r*i)%3==0 and (3*r+2*t+r*i)%9!=0
        assert 2**(nu+6)%9==r%9
# Final U,V pair. Rational identities also guarantee integrality if gq is integral.
for a,i,j,v in [(2,1,0,0),(3,0,1,-1),(5,1,1,-1),
                (21,0,1,-3),(23,1,1,-3),(27,0,0,-3),(29,1,0,-3)]:
    q=Q(a,4)
    assert (-2*q+i-3*j)/9==Q(v,2)
# Overlap of open intervals. After division by B, only -1/B depends on B.
for a,B,fs in [(2,3,[1,Q(5,9),Q(1,3)]),(3,3,[1,Q(5,9),Q(1,3)]),
               (5,9,[1,Q(19,27),Q(5,9),Q(1,3)]),(5,3,[1,Q(19,27)])]:
    q=Q(a,4)
    iv=[(B*q/f,B*(q+1)/f-1) for f in fs]
    assert all(l<h for l,h in iv)
    assert all(l2<h1 for (_,h1),(l2,_) in zip(iv,iv[1:]))
    assert iv[0][0]==B*q
    if len(fs)==2: assert iv[-1][1]>Q(27,4)
    else: assert iv[-1][1]==3*B*(q+1)-1
for a,b in [(2,2),(3,5),(5,3)]:
    assert 9*(Q(a,4)+1-Q(b,4))>1
windows=[(Q(a-4,8),Q(a,8)) for a in [21,23,27,29]]
assert windows[0][0]==Q(17,8) and windows[-1][1]==Q(29,8)
assert [b-c for (_,b),(c,_) in zip(windows,windows[1:])]==[Q(1,4),0,Q(1,4)]
assert windows[1][1]==Q(23,8)
print('10, 13: gaps, congruences and interval tables passed')
