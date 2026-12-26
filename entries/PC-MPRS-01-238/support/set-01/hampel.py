"""Exact checks for the first periodic term of n^n mod m. No external dependencies."""
import argparse, json, math
from fractions import Fraction as Q
from collections import Counter
from hashlib import sha256

def primes(B):
    return [p for p in range(2,B+1) if all(p%d for d in range(2,math.isqrt(p)+1))]

def parts(n):
    if n<1: raise ValueError("The modulus must be positive")
    p=2
    while p*p<=n:
        a=0
        while n%p==0:
            a+=1
            n//=p
        if a: yield p,a
        p+=1+(p!=2)
    if n>1:yield n,1

def pair(p,a):
    j=(a-1)//p if a>0 else 0
    return p*j,p*(j-int(j>0 and j%p==0))

def classify(m):
    fac=list(parts(m))
    H,t=map(max,zip((0,0),*(pair(p,a) for p,a in fac)))
    T=math.lcm(m,*(p-1 for p,a in fac))
    return dict(m=m,T=T,Hampel=H+1,first=t+1)

def direct(p,a):
    # Last failure computed by literal modular exponentiation, not the formula.
    return max((n for n in range(p,a,p) if pow(n,n,p**a)),default=0)

def product_sum(B,J):
    def term(p,h,allow):
        e=(h+p-1)//p+int(allow and h%(p*p)==0)
        return 1-Q(1,p**(p*e+1))
    ps=primes(B)
    return sum(math.prod(term(p,h,True) for p in ps) -
               math.prod(term(p,h,False) for p in ps) for h in range(1,J+1))

def count_by_residues(B,J):
    # Independent dynamic program. The joint histogram consists of *integer*
    # counts modulo the product of prime powers. Absorb H>J as soon as it occurs.
    state={(0,0):1}
    den=1
    for p in primes(B):
        cap=p*(J//p+1)+1
        den*=p**cap
        row=Counter()
        for a in range(cap):
            H=max(range(0,max(a,1),p))
            t=direct(p,a)
            assert (H,t)==pair(p,a)
            row[H,t]+=(p-1)*p**(cap-a-1)
        assert sum(row.values())==p**cap-1
        nxt=Counter()
        for (h,t),number in state.items():
            for (u,v),weight in row.items():
                nxt[max(h,u),max(t,v)]+=number*weight
        state=nxt
    return Q(sum(w for (h,t),w in state.items() if h>t),den)

def sample(L=10**6):
    # Scan divisibility by prime powers. A prime exponent >= p+1 is needed.
    H=[0]*(L+1)
    t=[0]*(L+1)
    for p in primes(L.bit_length()):
        a=p+1
        q=p**a
        while q<=L:
            h=p*((a-1)//p)
            s=direct(p,a)
            assert (h,s)==pair(p,a)
            for m in range(q,L+1,q):
                H[m]=max(H[m],h)
                t[m]=max(t[m],s)
            a+=1
            q*=p
    diffs=[m for m in range(1,L+1) if H[m]!=t[m]]
    assert diffs[0]==32
    for m in range(1,8193):
        r=classify(m)
        assert (H[m],t[m])==(r['Hampel']-1,r['first']-1)
        T=r['T']
        bound=m.bit_length()
        for d in (T,2*T,3*T):
            last=max((n for n in range(1,bound+4)
                      if pow(n,n,m)!=pow(n+d,n+d,m)),default=0)
            assert t[m]==last
    return dict(limit=L,errors=len(diffs),first_20=diffs[:20],direct_limit=8192,
                sha256=sha256(''.join(str(m)+'\n' for m in diffs).encode()).hexdigest())

def certificate():
    B,J=29,120
    S=product_sum(B,J)
    assert S==count_by_residues(B,J)
    E=Q(2,(B+1)**(B+2))+Q(1,2**(J+2))*(1+Q(2,J+1))
    k=35
    lo=math.floor((S-E)*10**k)
    hi=math.ceil((S+E)*10**k)
    assert 0<lo<hi<10**k
    return dict(B=B,J=J,finite=str(S),error_at_most=str(E),
                lower='0.'+str(lo).zfill(k),upper='0.'+str(hi).zfill(k),
                sample=sample(),cases=[classify(m) for m in (1,8,15,32,64,128,3**10,2**5*3**7)])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m',type=int,nargs='?')
    arg=parser.parse_args()
    print(json.dumps(certificate() if arg.m is None else classify(arg.m),indent=2))
