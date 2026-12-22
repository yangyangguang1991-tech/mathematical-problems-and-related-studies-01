"""Rational bounds in Appendix A. Run with assertions enabled."""
if not __debug__: raise RuntimeError("Enable assertions")
from fractions import Fraction as Q
from functools import lru_cache

c=Q(561459483566885,10**15)
def log(x):
    v=(x-1)/(x+1)
    return sum(2*v**(2*j+1)/(2*j+1) for j in range(30))
a=[log(Q(2))/3]
for k in range(1,41):
    a.append((a[-1]-Q(1,k*2**k))/3)
@lru_cache(None)
def F(x):
    if x<=1: return c*x
    b=1-log(x)
    if x>2:
        b+=sum(t*(1-(3-x)**(k+1))/(k+1) for k,t in enumerate(a))
    return c*x*b+F(x-1)

p=[Q(0)]*101
p[1]=Q(1)
eps=Q(1,10**8)
count=0
assert F(Q(3,2))-Q(1,2)>c/2+eps
for n in range(1,101):
    if n>1:
        for m in range(100,n-1,-1):
            p[m]+=p[m-n]/(n-1)
    if n<=19:
        for m in range(n+1,3*n+1):
            E=sum(p[:m+1])-n*F(Q(m,n))
            if m<=2*n:
                assert Q(-122,1000)+eps<E<Q(438,1000)-eps
            if m>=2*n:
                assert abs(E)<Q(43,100)-eps
            count+=1
for m in range(1,101):
    u=sum(p[:m+1])-m*c
    if m!=2: assert u>Q(1,100)
    if m>=3: assert u<Q(438,1000)
    if m>=20: assert Q(16,100)+eps<u<Q(183,1000)-eps
assert Q(1723,10000)+eps<u<Q(1724,10000)-eps
s=Q(67832089,76744800)+7*c/2-sum(abs(v-c) for v in p)
assert Q(9768,10**6)<s<Q(9770,10**6)-eps
assert count==380
import json
print(json.dumps(dict(checked=count,prefix100=str(u),remaining_abs_estimate=str(s))))
