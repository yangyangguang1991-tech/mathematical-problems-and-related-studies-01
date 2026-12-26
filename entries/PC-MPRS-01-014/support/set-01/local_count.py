"""Exact local count for the A205531 archive witness. Python 3.11+, no dependencies.
The 296-digit modulus and one parameter come from Michal Vavak, OMA PR 289158.
The search is deterministic. See papers/support-01.md for the completeness argument.
"""
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys,csv,io
if not __debug__:
    raise RuntimeError('Do not disable assertions.')
ROOT=Path(__file__).resolve().parent
info=json.loads((ROOT/'witness.json').read_text(encoding='utf8'))
N=int(info['N'])
Y=int(info['y'])
PRIMES=info['primes']

def factors(k):
    f=2
    while f*f<=k:
        if k%f==0:
            yield f
            while not k%f:
                k//=f
        f+=1
    if k>1:
        yield k

def generator(p,m):
    """An element of verified order m in the prime field."""
    if m==1:
        return 1
    divisors=list(factors(m))
    for a in range(2,p):
        u=pow(a,(p-1)//m,p)
        if all(pow(u,m//q,p)!=1 for q in divisors):
            assert pow(u,m,p)==1
            return u
    raise AssertionError

def trace(t,k,p):
    """For u+1/u=t return u^k+1/u^k by doubling."""
    a,b=2,t
    for bit in bin(k)[2:]:
        if bit=='0':
            a,b=(a*a-2)%p,(a*b-t)%p
        else:
            a,b=(a*b-t)%p,(b*b-2)%p
    return a

def traces(p,k,period):
    """Traces of the cyclic group of order k, either split or norm one."""
    assert period in (p-1,p+1) and period%k==0
    if k==1:
        return {2}
    fs=list(factors(k))
    for a in range(p):
        t=trace(a,period//k,p)
        if trace(t,k,p)==2 and all(trace(t,k//q,p)!=2 for q in fs):
            break
    else:
        raise AssertionError
    a,b=2,t
    res=set()
    for _ in range(k//2+1):
        res.add(a)
        a,b=b,(b*t-a)%p
    assert len(res)==k//2+1
    return res

def make_root(p):
    """Deterministic modular square root, or None."""
    if p%4==3:
        def root(u):
            r=pow(u,(p+1)//4,p)
            return r if r*r%p==u else None
        return root
    q,e=p-1,0
    while q%2==0:
        q//=2
        e+=1
    c0=generator(p,2**e)
    def root(u):
        if not u:
            return 0
        if pow(u,(p-1)//2,p)!=1:
            return None
        x,t,c,m=pow(u,(q+1)//2,p),pow(u,q,p),c0,e
        while t!=1:
            a,i=t,0
            while a!=1:
                a=a*a%p
                i+=1
                assert i<m
            b=pow(c,1<<(m-i-1),p)
            x,c,m=x*b%p,b*b%p,i
            t=t*c%p
        assert x*x%p==u
        return x
    return root

def by_trace(p,k,period):
    ts=traces(p,k,period)
    root=make_root(p)
    for u in ts:
        v=(u+2)%p
        r=root(v*(v-3)%p)
        if r is None:
            continue
        for delta in ((r,-r) if r else (0,)):
            a=(v-4+delta)%p
            if 2*a>p or not (5-2*a)%p or not (5+2*a)%p:
                continue
            if ((4-a)**2*pow(5-2*a,-1,p)-2)%p in ts:
                yield a

def by_norm(p,m):
    base=generator(p,m)
    a=1
    for _ in range(m):
        y=(a-5)%p
        if y%2==0 and pow(10-a,m,p)==1:
            yield y//2
        a=a*base%p
    assert a==1

def test(p,y,k):
    """Check the congruence using Z=X+2 and Z^2=(4+y)Z-(5+2y)."""
    t,d=(4+y)%p,(5+2*y)%p
    a,b=1,0
    for bit in bin(k)[2:]:
        a,b=(a*a-d*b*b)%p,(2*a*b+t*b*b)%p
        if bit=='1':
            a,b=-d*b%p,(a+t*b)%p
    return a==d and b==0

def local(p):
    g=gcd(N-p,p*p-1)
    m=gcd(N-1,p-1)
    s=g//m
    d=gcd(N+1,p-1)
    assert g%m==0 and (p+1)%s==0 and d<=34
    method='norm' if m<=2*s else 'trace'
    first=by_norm(p,m) if method=='norm' else by_trace(p,s,p+1)
    ex=(N+1)%(p*p-1)
    found={1:set(),-1:set()}
    for sign,candidates in [(-1,first),(1,by_trace(p,d,p-1))]:
        for a in candidates:
            if pow(a*a-4,(p-1)//2,p)!=sign%p:
                continue
            if test(p,a,ex) and test(p,-a,ex):
                found[sign].update((a,(-a)%p))
    if p<=5000:
        simple={a for a in range(p) if (a*a-4)%p and test(p,a,N+1) and test(p,-a,N+1)}
        assert simple==found[1]|found[-1]
    assert Y%p in found[-1]
    return (p,m,s,d,method,len(found[-1]),len(found[1]))

def main():
    assert len(PRIMES)==len(set(PRIMES))==57 and prod(PRIMES)==N
    assert all(p>5 and list(factors(p))==[p] for p in PRIMES)
    assert N%73==0 and 0<Y<N and gcd(N,Y*(Y*Y-4)*(25-4*Y*Y))==1
    assert test(N,Y,N+1) and test(N,-Y,N+1)
    assert all(pow(Y*Y-4,(p-1)//2,p)==p-1 for p in PRIMES)
    print("Composite witness verified. Distinct prime factors:",len(PRIMES),flush=True)
    total,delta=1,1
    buf=io.StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(['p','m','s','d','inert_filter','inert_count','split_count'])
    for p in PRIMES:
        row=local(p)
        out.writerow(row)
        i,j=row[-2:]
        total*=i+j
        delta*=j-i
        if '--verbose' in sys.argv:
            print(*row,flush=True)
    assert (total-delta)%2==0
    count=(total-delta)//2
    if '--table' in sys.argv:
        print(buf.getvalue(),end='')
    else:
        assert buf.getvalue()==(ROOT/'local-counts.csv').read_text(encoding='utf-8-sig')
    print("Number of valid parameters modulo N:",count)
    print("Independent sign choices from the given witness:",2**57)
    print("Local counts checked by full enumeration up to p=5000.")
if __name__=='__main__':
    main()
