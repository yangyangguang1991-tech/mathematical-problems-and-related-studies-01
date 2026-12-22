"""Check the local factors and the large-prime decomposition in the mean-value problem."""
from fractions import Fraction as Q
from math import comb, isqrt, prod
import json

def euler_bound(n, m, degree=110, digits=45):
    # Euler--Maclaurin applied to H_N-H_n followed by N -> infinity.
    B = [Q(1)]
    for j in range(1, 2*m+1):
        B.append(-sum(comb(j+1,k)*B[k] for k in range(j)) / (j+1))
    assert B[1:5] == [Q(-1,2),Q(1,6),0,Q(-1,30)]
    series = [B[j]/(j*n**j) for j in range(2,2*m+1,2)]
    mid = sum(Q(1,j) for j in range(1,n+1))-Q(1,2*n)+sum(series)
    radius = abs(series[-1])
    a,b = mid-radius,mid+radius
    assert 0 < a < b < degree+2
    # Positive Taylor terms. The tail starting at degree+1 is at most geometric.
    u,v = Q(1),Q(1)
    lo,hi = u,v
    for j in range(1,degree+1):
        u,v = u*a/j,v*b/j
        lo += u
        hi += v
    hi += v*b/(degree+1)/(1-b/(degree+2))
    scale = 10**digits
    lower = (lo*scale)//n
    upper = -((-hi*scale)//n)
    assert upper-lower==1
    def dec(k):
        return str(k//scale)+'.'+str(k%scale).zfill(digits)
    return dict(n=n,m=m,degree=degree,places=digits,lower=dec(lower),upper=dec(upper))

def shape(x):
    primes = [p for p in range(2,x+1) if all(p%d for d in range(2,isqrt(p)+1))]
    powers = {}
    for p in primes:
        q = p
        powers[p] = []
        while q <= x:
            powers[p].append(q)
            q *= p
    mask = {q:1<<i for i,q in enumerate(sum(powers.values(),[]))}
    # Direct test using exact p-adic valuations.
    vals = [0]+[sum(mask[q] for p in primes for q in powers[p]
                    if n%q==0 and n%(q*p)) for n in range(1,x+1)]
    return primes,powers,mask,vals

def exhaustive(x=30):
    primes,powers,bits,vals = shape(x)
    assert len(bits)==16 and x==30
    # A discarded prime power above x has f(p^j)=0 by convention here.
    tab = {}
    for p in primes:
        tab[p]={}
        for choice in range(1<<len(powers[p])):
            selected = sum(bits[q] for i,q in enumerate(powers[p]) if (choice>>i)&1)
            pp = powers[p]+[p*powers[p][-1]]
            f = [1]+[int(bool(bits[q]&selected)) for q in powers[p]]+[0]
            delta = [(q,f[j]-f[j-1]) for j,q in enumerate(pp,1) if f[j]!=f[j-1]]
            local = Q(p-1,p)*(1+sum((Q(f[j],q) for j,q in enumerate(pp,1)),Q(0)))
            assert local == 1+sum(Q(c,q) for q,c in delta)
            tab[p][selected] = (delta,local)
    pmask={p:sum(bits[q] for q in powers[p]) for p in primes}
    y=isqrt(x)
    small=sum(pmask[p] for p in primes if p<=y)
    large=[p for p in primes if p>y]
    table={}
    checks=0
    # Recursion for every choice of prime powers and integer input up to x.
    masks=[0]
    F={0:list(range(x+1))}
    V={0:Q(1)}
    for p in primes:
        newF,newV={},{}
        for i in masks:
            for j,(delta,local) in tab[p].items():
                new=i|j
                seq=F[i]
                G=[seq[t]+sum(c*seq[t//q] for q,c in delta) for t in range(x+1)]
                seen=sum(pmask[k] for k in primes if k<=p)
                count=0
                for t in range(1,x+1):
                    count+=int(vals[t]&seen&~new==0)
                    assert count==G[t]
                    checks+=1
                newF[new]=G
                newV[new]=V[i]*local
        masks=sorted(newF)
        F,V=newF,newV
        if p<=y:
            table=F,V
    Fy,Vy=table
    low,high=(Q(10000),0),(Q(-10000),0)
    count=0
    for sel in masks:
        ys=sel&small
        # Subtract multiples of disallowed large primes.
        lost=sum(Fy[ys][x//p] for p in large if not sel&bits[p])
        assert F[sel][x]==Fy[ys][x]-lost
        # Match each formal coefficient of log p, clearing x V_y.
        excess=0
        for p in large:
            left=int(not (sel&bits[p]))*Fy[ys][x//p]
            right=sum(int(not (sel&bits[p]) and not (vals[m]&~sel))
                      for m in range(1,y+1) if m*p<=x)
            assert left==right
            excess+=right
            count+=1
        assert excess==lost
        D=Q(F[sel][x],x)/V[sel]-1
        low,high=min(low,(D,sel)),max(high,(D,sel))
    assert masks==list(range(65536))
    def describe(pair):
        d,sel=pair
        return dict(D=str(d),ones=[q for q in bits if sel&bits[q]])
    return dict(x=x,independent_powers=list(bits),cases=len(masks),
                F_checks=checks,log_coefficients=count,min=describe(low),
                max=describe(high))

def fractional():
    # Non-binary samples, non-integral x, nonzero local values even above x.
    tests=0
    for m in [2,3,4,8,9,10,15,25,30,31,49,64,80,121]:
        for x in [Q(m),Q(m)+Q(2,3)]:
            primes,powers,_,_=shape(m)
            y=isqrt(m)
            for seed in [0,1,5]:
                def f(q):
                    return Q((seed+q*7)%13,12) if q<=m else Q(2,7)
                def fz(n,z):
                    return prod((f(q) for p in primes if p<=z for q in powers[p]
                                 if n%q==0 and n%(p*q)),start=Q(1))
                def loc(p):
                    last=p*powers[p][-1]
                    v=Q(p-1,p)*(1+sum(f(q)/q for q in powers[p]))+f(last)/last
                    prefix=Q(1)
                    prev=Q(1)
                    for q in powers[p]+[last]:
                        prefix+=(f(q)-prev)/q
                        prev=f(q)
                    assert prefix==v
                    return v
                def F(t,z):
                    return sum(fz(n,z) for n in range(1,int(t)+1))
                V=prod((loc(p) for p in primes if p<=y),start=Q(1))
                def D(t):return F(t,y)/(t*V)-1
                lhs=F(x,m)/(x*V)
                rhs=1+D(x)
                for p in primes:
                    if p<=y: continue
                    c=(1-f(p))*(1+D(x/p))/p
                    assert c==(1-f(p))*sum(fz(k,m) for k in range(1,y+1) if k*p<=x)/(x*V)
                    rhs-=c
                assert rhs==lhs
                tests+=1
    return tests

def run():
    assert __debug__
    e=[euler_bound(n,m) for n,m in [(100,16),(128,15)]]
    assert e[0]['lower']==e[1]['lower'] and e[0]['upper']==e[1]['upper']
    return dict(e_gamma=e,binary=exhaustive(),rational_cases=fractional())

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(run(),indent=2))
