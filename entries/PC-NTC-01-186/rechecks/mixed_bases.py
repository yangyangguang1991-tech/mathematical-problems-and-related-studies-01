"""Finite checks for the base classification and the three factorial coordinates."""
from math import gcd

def reduce_poly(a,b):
    a=a.copy()
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]*pow(b[-1],-1,17)
        for i,u in enumerate(b):
            a[k+i]=(a[k+i]-u*c)%17
        while a and a[-1]==0:
            a.pop()
    return a

def check_irreducible():
    p=[1,1,4,1,-1]
    h=[0]*290
    h[289],h[1]=1,-1
    x=reduce_poly(h,p)
    for y in [[3,8,12,9],[4,15,15],[9,6],[11]]:
        assert x==y
        p,x=x,reduce_poly(p,x)
    assert not x
    print('Quartic remainder sequence checked modulo 17')

def label(a):
    factors=[]
    q=2
    while q*q<=a:
        k=0
        while a%q==0:
            a//=q
            k+=1
        if k:
            factors.append((q,k))
        q+=1
    if a>1:
        factors.append((a,1))
    h=gcd(*(k for p,k in factors))
    b=1
    for p,k in factors:
        b*=p**(k//h)
    return b,h

def counts(inputs,q,cap):
    d={}
    for b,h in inputs:
        while h%q==0:
            h//=q
        d[b,h]=d.get((b,h),0)+1
    return sum(min(cap,x) for x in d.values())

def main():
    check_irreducible()
    for a in range(2,1000):
        b,h=label(a)
        assert b**h==a and label(b)==(b,1)
    add=counts(map(label,[2,3,4,6,1024]),10,1)
    c=counts(map(label,[2,3,6]),625,2)
    assert 2*add+c==11
    assert counts([(2,1),(2,625),(2,390625)],625,2)==2
    assert counts([(2,5**j) for j in range(4)],625,2)==4
    print('Class totals 11, 2 and 4')
    phases=[0]
    for j in range(8):
        phases=[(u+v+j*r)%4 for r,v in enumerate([0,0,1,0,2]) for u in phases]
    assert phases[2]==1
    for n in range(1,len(phases)):
        u,r=divmod(n,5)
        assert phases[n]==(phases[u]+u+[0,0,1,0,2][r])%4
        assert ((1+(-1)**phases[n])//2-[1,0,-1,0][phases[n]])%2==0
    for k in range(2,16):
        for l in [k*k,625*k*k-1]:
            h=l+k
            d=h+4+(4*h)//(k+1)
            assert (d-h-3)*(k+1)>4*h
    print('All',len(phases),'phase coefficients and the binary identity checked')

if __name__=='__main__':
    main()
