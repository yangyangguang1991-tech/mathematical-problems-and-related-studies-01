"""Independent integer replay of the frequency construction and its Taylor coefficients."""
from fractions import Fraction
from math import comb, factorial
from functools import reduce
from argparse import ArgumentParser
import json
def product(a,b):
    c={}
    for (i,j),v in a.items():
        for (x,y),w in b.items():
            k=i+x,j+y
            c[k]=c.get(k,0)+v*w
    return {k:v for k,v in c.items() if v}
def trim(p):
    p=list(p)
    while p and not p[-1]: p.pop()
    return p
def monic(p):
    p=trim(p)
    return [Fraction(v,p[-1]) for v in p] if p else []
def gcd(a,b):
    a,b=monic(a),monic(b)
    while b:
        while len(a)>=len(b):
            k=len(a)-len(b)
            x=a[-1]
            for j,c in enumerate(b): a[k+j]-=x*c
            a=trim(a)
        a,b=b,monic(a)
    return a
def build(h,show=False):
    h=trim(h)
    if len(h)<2: raise ValueError('positive degree required')
    d=len(h)-1
    s=3+2*max(abs(v) for v in h[:-1])//abs(h[-1])
    L=(d+1)*s
    A={(s,1):L,(0,0):-d*s,(L,0):-s}
    B={(L,0):1,(0,0):-1}
    one={(0,0):1}
    powers=[one]
    for k in range(d): powers.append(product(powers[-1],B))
    V={(0,0):h[-1]}
    for j in reversed(range(d)):
        V=product(V,A)
        for k,v in powers[d-j].items(): V[k]=V.get(k,0)+h[j]*v
    V={k:v for k,v in V.items() if v}
    support={(s*(j+(d+1)*ell),j) for ell in range(d+1) for j in range(d+1-ell)}
    if set(V)!=support or len({a for a,b in V})!=len(V): raise ArithmeticError('support')
    def T(q):
        return trim([comb(q,i)*sum(c*a**(q-i)*b**i for (a,b),c in V.items()) for i in range(q+1)])
    if any(T(q) for q in range(d)): raise ArithmeticError('lower moments')
    if T(d)!=[factorial(d)*L**d*v for v in h]: raise ArithmeticError('first nonzero moment')
    G=monic(h)
    degrees=[d]
    while len(G)>1:
        next_g=gcd(G,[i*v for i,v in enumerate(G) if i])
        if gcd(G,T(d+len(degrees)))!=next_g: raise ArithmeticError('multiplicity filtration')
        G=next_g;degrees.append(len(G)-1)
    result=dict(poly=h,degree=d,S=s,L=L,term_count=len(V),taylor_gcd_degrees=degrees)
    if show: result['coefficients_a_b_c']=[[a,b,c] for (a,b),c in sorted(V.items())]
    return result
if __name__=='__main__':
    P=ArgumentParser();P.add_argument('--poly');P.add_argument('--terms',action='store_true');a=P.parse_args()
    tests=[[12,0,16,0,7,0,1],[-2,0,0,0,1],[1,0,6,0,1],[1,-3,2],[0,-1,1]]
    if a.poly: tests=[[int(v) for v in a.poly.split(',')]]
    print(json.dumps([build(h,a.terms) for h in tests],indent=2))
