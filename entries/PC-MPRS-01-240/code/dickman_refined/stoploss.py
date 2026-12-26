"""Rational lower bounds for the truncated stop-loss moment."""
from fractions import Fraction as F
import json
def lower(n):
    a=F(7,10)
    c=F(9,16)
    p=[F(0),F(1)]+[F(0)]*(n-1)
    for j in range(2,n+1):
        for k in range(n,j-1,-1):
            p[k]+=p[k-j]/(j-1)
    return a-2*n*c*a**3/3+2*sum(p[k]*max(a-F(k,n),0)**2 for k in range(1,n+1))
def run():
    a=F(7,10)
    rest=a-F(9,16)*a*a/2-F(1,17)
    v=[lower(n) for n in range(1,17)]
    assert min(v+[rest])>F(1,2)
    return dict(lower_bounds_for_1_to_16=list(map(str,v)),min_small=str(min(v)),from_17=str(rest))
if __name__=='__main__':print(json.dumps(run(),indent=2))
