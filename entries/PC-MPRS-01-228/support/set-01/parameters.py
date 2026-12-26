"""Check the rational examples in papers/support-02.md. No third-party packages or online data required."""
from fractions import Fraction as F
from math import ceil
import json

d=F('0.525')
def bounds(delta,alpha):
    h=ceil((F('0.5')-alpha)/(2*delta-1))
    astar=max(2*h*(1-delta)-alpha,2*(h-1)*delta+alpha)/(2*h-1)
    geom=2*(delta-alpha)/(2*h-1)
    cap=min(4*delta-2,(36*delta-17)/19,(120*delta-61)/19)
    printed=min(geom,(36*delta-17)/19)
    return h,astar,geom,cap,printed

h,u,w,cap,nu=bounds(d,F('.052'))
assert h==9 and nu>F('.053')>F('.052')
h,u,*_=bounds(d,F('.476'))
s1=(3*d+1-4*u)/2
s2=(3+d-4*u)/5
s3=(3+d-4*u)/2
assert s2<F('.330')<min(s1,s3)
_,_,_,g,n=bounds(F('.5249'),F('.46'))
assert g==F('.0996') and n>g
t=F('.5248')
a,b=F('.4'),F('.27')
_,u2,*_=bounds(t,a)
lhs=max(2-2*t,2*a)+max(1-t,2*b)
assert lhs<1+t and u2+b>(1+t)/2
points=[F('.475'), F(233,480), F('.5')]
def upper(v):
    return min((3*d+1-4*v)/2,(3+d-4*v)/5)
def I(v):return 2*upper(v)-(1+d)+2*v
def H(v):return (1+3*d-4*v)/8
for v in points:
    assert I(v)<=H(v) and I(v)<=upper(v)-(1-d)/2 and I(v)<upper(v)/3
assert I(points[1])==H(points[1])
assert min(map(upper,points))==F('.2875')
r={'nu(.052)':nu,'BHP_s1':s1,'BHP_s2':s2,'BHP_printed_s2':s3,
   'cap':g,'printed_nu':n,'Li5248_lhs':lhs,'Li5248_rhs':1+t,
   'Kumchev_lhs':u2+b,'Kumchev_rhs':(1+t)/2,
   'I=H at':points[1],'min_upper':min(map(upper,points))}
out={k:[str(v),float(v)] for k,v in r.items()}
print(json.dumps(out,indent=2))
