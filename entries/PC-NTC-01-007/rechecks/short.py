
from fractions import Fraction as F
T = set(map(F, ("1/4 3/10 1/3 5/14 3/8 8/21 5/9 4/7 "
                "3/5 5/8 9/14 5/7 7/9 4/5 20/21").split()))
V = T | {1/t for t in T}
B = V | {-t for t in V}
H = {u+v for u in B for v in B}
J = {u*v for u in B for v in B}
assert len(B) == 60 and 2 not in B
assert {2+b for b in B} <= H and {2*b for b in B} <= J
assert 4 not in H and 4 not in J and (len(H), len(J)) == (1299,666)
