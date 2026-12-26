"""Exact outlier classification for a positive rational node vector and one negative node."""
from fractions import Fraction as Q
from functools import reduce
from math import prod,lcm,gcd
from argparse import ArgumentParser
import json
def hs(u,n):
    a=[Q(1)]+[Q(0)]*n
    for x in u:
        for j in range(1,n+1): a[j]+=x*a[j-1]
    return a
def poly(u,s):
    h=hs(u,2*s+1)
    return [(-1)**j*c for j,c in enumerate(reversed(h))]
def val(f,x):
    y=Q(0)
    for a in reversed(f): y=y*x+a
    return y
def bracket(u,s,bits=48):
    f=poly(u,s);lo=max(u);hi=sum(u)
    if val(f,hi)==0: return [hi,hi],f
    if not val(f,lo)>0>val(f,hi):raise ArithmeticError('initial signs')
    for _ in range(bits):
        m=(lo+hi)/2;v=val(f,m)
        if not v:return [m,m],f
        if v>0:lo=m
        else:hi=m
    return [lo,hi],f
def locate(u,B):
    k=len(u)+1
    if B<=0 or B in u:raise ValueError('positive distinct absolute bases required')
    roots=list(range(k-1))
    if min(u)<B<max(u):return roots
    if B<min(u):v=[1/x for x in u];b=1/B;forward=False
    else:v=u;b=B;forward=True
    x=v+[-b];c=[1/prod(z-y for y in x if y!=z) for z in x]
    # h_j of the signed nodes is sum c_i*x_i^(k-1+j), including negative node.
    s=0
    while True:
        y=sum(c0*z**(k+2*s) for c0,z in zip(c,x))
        if not y:roots.append(k+2*s if forward else -2-2*s)
        if y<=0:return sorted(roots)
        s+=1
def certificate(u,B):
    z=u+[-B];c=[1/prod(v-x for x in z if x!=v) for v in z]
    M=lcm(*(a.denominator for a in c));b=[int(a*M) for a in c]
    if b[-1]<0:b=[-a for a in b]
    return {'B':str(B),'integer_coefficients':b,'roots':locate(u,B)}
def bypos(u,n):
    k=len(u)+1
    if n>=k and (n-k)%2==0: s=(n-k)//2;v=u;reverse=False
    elif n<=-2 and n%2==0:s=(-n-2)//2;v=[1/x for x in u];reverse=True
    else:raise ValueError('not an allowable extra position')
    b,f=bracket(v,s)
    if reverse:b=[1/b[1],1/b[0]]
    return dict(position=n,parameter_interval=list(map(str,b)),polynomial_in=('1/B' if reverse else 'B'),coefficients_low_first=list(map(str,f)))
if __name__=='__main__':
    P=ArgumentParser();P.add_argument('--nodes',default='1,2,3,4');P.add_argument('--base');P.add_argument('--extra',type=int);a=P.parse_args()
    u=list(map(Q,a.nodes.split(',')))
    if len(u)<2 or min(u)<=0 or len(set(u))!=len(u):raise ValueError('need distinct positive nodes')
    k=len(u)+1
    out=certificate(u,Q(a.base)) if a.base else bypos(u,a.extra) if a.extra is not None else {'examples':[certificate(u,sum(u)),certificate(u,1/sum(1/x for x in u))],'placements':[bypos(u,j) for j in [k,k+2,k+20,k+200,-2,-4,-22]]}
    print(json.dumps(out,indent=2))