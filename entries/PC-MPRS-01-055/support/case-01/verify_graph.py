"""Exact and reproducible sample comparisons for the zero-radius results.
Schur counts and all sign/comparison tests are integer or rational."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from math import gcd,prod
from functools import reduce
import json
def threshold(m,steps=40):
    lo=Q(0);hi=Q(1)
    for _ in range(steps):
        r=(lo+hi)/2
        if sum(r**j/(1+r**j) for j in m)<1:lo=r
        else:hi=r
    return lo,hi
def cubic_schur(pol,r):
    d=len(pol)-1; p=[x*r.numerator**i*r.denominator**(d-i) for i,x in enumerate(pol)]
    count=0
    for i in range(d,0,-1):
        a,b=p[0],p[-1]
        if abs(a)==abs(b):raise ArithmeticError("uncertain boundary")
        if abs(a)>abs(b):p=[a*p[j]-b*p[i-j] for j in range(i)]
        else:
            count+=1;p=[b*p[j+1]-a*p[i-j-1] for j in range(i)]
        g=reduce(gcd,p); p=[x//g for x in p]
    if p[0]==0:raise ArithmeticError("boundary")
    return count
def diagring(K,b):
    p=[0]*(2*b);p[0]=1;p[b]=K-1;p[-1]=-K
    lo=Q(0);hi=Q(99,100)
    assert cubic_schur(p,hi)>0
    for _ in range(35):
        mid=(lo+hi)/2
        if cubic_schur(p,mid):hi=mid
        else:lo=mid
    return lo,hi
def direct(m):
    n=len(m);ed=[(i,(i+1)%n) for i,k in enumerate(m) for _ in range(k)]
    q=[Q(1+(j*7)%13,16) for j in range(len(ed))]
    ans=0
    for flags in product([False,True],repeat=len(ed)):
        par=list(range(n))
        def find(i):
            while i!=par[i]:i=par[i]
            return i
        for (x,y),keep in zip(ed,flags):
            if keep:par[find(x)]=find(y)
        if len(set(find(i) for i in range(n)))==1:
            ans+=prod((1-v if flag else v) for v,flag in zip(q,flags))
    z=[];idx=0
    for k in m:z.append(prod(q[idx:idx+k]));idx+=k
    formula=prod(1-x for x in z)*(1+sum(x/(1-x) for x in z))
    assert ans==formula
def main():
    for m in [[1,1,1],[1,2,3],[1,2,2,3],[2,3,2,1],[3,1,1,2,2]]:direct(m)
    compare=0
    for n in range(3,9):
        for lam in range(2,8):
            b=(lam+1)//2; target=(lam//2,)+(b,)*(n-1)
            # One exact rational point strictly above the target threshold;
            # all distinct competitors in this finite sample must still be below 1.
            _,r=threshold(target)
            for l in range(3,n+1):
                for m in combinations_with_replacement(range(1,5),l):
                    if m[:2][0]+m[:2][1]<lam or (l==n and m==target):continue
                    assert sum(r**i/(1+r**i) for i in m)<1
                    compare+=1
    # All the small intervals are only examples; the argument in the PDF proves the parameter ranges.
    examples={}
    for n,b in [(4,2),(19,3),(151,3),(1001,4)]:
        rv=threshold([b-1]+[b]*(n-1));hv=diagring(n-1,b)
        assert rv[1]<hv[0]
        examples[f'{n},{b}']={'multi':[str(x) for x in rv],'diagonal':[str(x) for x in hv]}
    r=Q(13,25)
    assert cubic_schur([1,3,6,6],r)==2 and 2*r*r+3*r**3<1
    print(json.dumps({'small_graph_edge_state_enumerations':5,'rational_strict_cycle_comparisons':compare,
        'complete_graph_four_roots_inside_13_over_25':2,'examples_n_b':examples},indent=2))
if __name__=='__main__':main()