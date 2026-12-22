"""Independent complete-period square sieve. Standalone Python 3.9+, gmpy2 recommended."""
import sys,json,time
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,lcm,prod
from functools import lru_cache
from pathlib import Path

RULES = Path(__file__).with_name("rules.json")
try:
    from gmpy2 import mpz as Z,jacobi
except ImportError:
    Z = int
    def jacobi(a,b):
        a %= b
        j = 1
        while a:
            u = (a & -a).bit_length()-1
            a >>= u
            if u%2 and b%8 in (3,5):
                j=-j
            if a%4 == b%4 ==3:
                j=-j
            a,b=b%a,a
        return j if b==1 else 0

R=(1,0,0,0)


def rules():
    raw = RULES.read_bytes()
    obj = json.loads(raw)
    print("SHA-256",sha256(raw).hexdigest(),"rows",len(obj),flush=True)
    ans = {}
    for r,m,l,forms in obj:
        assert all(type(x) is int and 0<=x<12 for x in (r,m,l))
        assert (r,m,l) not in ans and len(forms)<=2
        assert all(len(F)==4 and all(type(a) is int for a in F) for F in forms)
        ans[r,m,l]=[tuple(F) for F in forms]
    for T in product(range(12),repeat=3):
        arr=ans.setdefault(T,[])
        if len(arr)<2:
            arr.append(R)
    print("No r-factor:",sorted(t for t,row in ans.items() if R not in row),flush=True)
    assert sum(R not in row for row in ans.values())==5
    assert ans[11,1,11]==[(0,1,0,-1),R]
    return ans


@lru_cache(None)
def divisors(t):
    return [d for d in range(1,t+1) if t%d==0]


@lru_cache(None)
def phi(d):
    v=(Z(1)<<d)-1
    for t in divisors(d)[:-1]:
        z=phi(t)
        assert v%z==0
        v//=z
    return v


@lru_cache(None)
def pieces(d):
    N=phi(d)
    ans=[]
    # Factorization is optional; no primality assumption is required.
    def extract(a):
        nonlocal N
        if a>1 and N%a==0:
            ans.append(a)
            while N%a==0:
                N//=a
    extract(gcd(d,int(N)))
    step = d if d%2==0 else d*2
    for i in range(1,20001):
        v=1+i*step
        if v*v>N:break
        if N%v==0:extract(v)
    if N>1:
        ans.append(N)
    for a in ans:
        assert a>1 and a%2 and pow(2,d,int(a))==1
    return ans


def check_mod(d,mod):
    if mod<100000:
        n=int(mod)
        qr=bytearray(n)
        for i in range(n//2+1):
            qr[i*i%n]=1
        y=[pow(2,i,n) for i in range(d)]
        xx=[(a-1)**2%n for a in y]
        yy=[4*(a-1)%n for a in y]
        def ok(r,m,l):
            return qr[(xx[m%d]+y[l%d]*yy[r%d])%n]
        return ok
    # Keep the Jacobi test for arbitrary odd divisors, including composites.
    mod=Z(mod)
    def ok(r,m,l):
        x=(Z(1) << (m%d))-1
        a=x*x+(((Z(1)<<(r%d))-1)<<((l%d)+2))
        return jacobi(a,mod)>=0
    return ok


def tests(old,n):
    factors=[]
    for d in divisors(n):
        if old%d:
            factors.extend((d,a) for a in pieces(d))
    return [check_mod(d,a) for d,a in sorted(factors,key=lambda x:x[1])]


def valid(T,checks):
    for fn in checks:
        if not fn(*T):
            return False
    return True


def base12():
    checks=tests(1,12)
    return [T for T in product(range(12),repeat=3) if valid(T,checks)]


def run_direct(p,rows,B):
    assert gcd(1440,p)==1 and p>1
    start=time.monotonic()
    n=12
    states=B
    stats=[]
    for ratio in (p,2,2,3,5,2):
        d=n*ratio
        fns=tests(n,d)
        seen=0
        good=[]
        for r,m,l in states:
            for i in range(r,d,n):
                if n==12 and i%p==0 and R in rows[r,m,l]:
                    continue
                for j in range(m,d,n):
                    for k in range(l,d,n):
                        if n==12:
                            flag=False
                            for a,b,c,e in rows[r,m,l]:
                                if (a*i+b*j+c*k+e)%p==0:
                                    flag=True
                                    break
                            if flag:continue
                        seen+=1
                        if valid((i,j,k),fns):
                            good.append((i,j,k))
        states=good
        n=d
        stats.append([n,len(fns),seen,len(states),sum(t[0]%p==0 for t in states)])
        print(p,stats[-1],round(time.monotonic()-start,2),flush=True)
        if not states:break
    if p==7 and states: states=extend7(states)
    print("remainders",p,len(states),states[:20],flush=True)
    return stats,states



def run(p,rows,B):
    assert p>1 and gcd(p,1440)==1 and all(p%i for i in range(2,isqrt(p)+1))
    start=time.monotonic()
    n=1
    states=[(0,0,0)]
    stats=[]
    special=[t for t in B if R not in rows[t]]
    assert len(special)==5
    for ratio in (p,2,2,3,2,2,3,5,2):
        d=n*ratio
        fns=tests(n,d)
        g=gcd(d,12)
        eligible={tuple(a%g for a in x) for x in B}
        exceptional={tuple(a%g for a in x) for x in special}
        seen=0
        good=[]
        for r,m,l in states:
            for i in range(r,d,n):
                zero=(i%p==0)
                for j in range(m,d,n):
                    for k in range(l,d,n):
                        if d<=12*p:
                            proj=(i%g,j%g,k%g)
                            if proj not in (exceptional if zero else eligible):
                                continue
                            if d==12*p and any((a*i+b*j+c*k+e)%p==0 for a,b,c,e in rows[proj]):
                                continue
                        seen+=1
                        if valid((i,j,k),fns):
                            good.append((i,j,k))
        states=good
        n=d
        stats.append([n,len(fns),seen,len(states),sum(t[0]%p==0 for t in states)])
        print(p,stats[-1],round(time.monotonic()-start,2),flush=True)
        if not states:break
    if p==7 and states: states=extend7(states)
    print("remainders",p,len(states),states[:20],flush=True)
    return stats,states


def extend7(states):
    # Square classes at 7-th roots of unity can be invisible up to 1440*7.
    # One further factor 7 suffices; the new tests can stop at d=392.
    period=1440*7
    expected=set()
    for i in range(1,7):
        y=1440*i
        for T in [(-2*y,1-y,1+y),(-3*y,-1-2*y,-1+y)]:
            expected.add(tuple(s%period for s in T))
    assert expected==set(states) and len(states)==12
    refined=[(i,j,k) for r,m,l in states
             for i in range(r,period*7,period)
             for j in range(m,period*7,period)
             for k in range(l,period*7,period)]
    print("p=7 refinement",period*7,len(refined),flush=True)
    for d in divisors(period*7):
        if period%d and d<=392:
            fns=[check_mod(d,a) for a in pieces(d)]
            refined=[T for T in refined if valid(T,fns)]
            print("p=7 extra order",d,"remaining",len(refined),flush=True)
    return refined


def small_group(modulus,rows,B):
    n=12
    states=B
    if modulus==4:
        states=[(r,m,l) for r,m,l in states
                if prod(a*r+b*m+c*l+k for a,b,c,k in rows[r,m,l])%4]
        print("small",modulus,n,len(states),flush=True)
    path={
        4:  (24,48,144,720,1440,7200),
        60: (60,120,240,720,1440,7200),
        9:  (24,48,144,720,1440,7200,21600),
        25: (60,300,600,1200,3600,7200,36000),
    }[modulus]
    for d in path:
        assert d%n==0
        if modulus==9 or (modulus==25 and d==36000):
            ceiling=3000 if modulus==9 else 2000
            fns=[check_mod(k,a) for k in divisors(d) if n%k and k<ceiling for a in pieces(k)]
        else:
            fns=tests(n,d)
        out=[]
        for r,m,l in states:
            terms=rows[r%12,m%12,l%12]
            for i in range(r,d,n):
                for j in range(m,d,n):
                    for k in range(l,d,n):
                        if d%modulus==0 and n%modulus:
                            value=1
                            for a,b,c,e in terms:
                                value*=a*i+b*j+c*k+e
                            if value%modulus==0:continue
                        if valid((i,j,k),fns):
                            out.append((i,j,k))
        states=out
        n=d
        print("small",modulus,n,len(states),flush=True)
        if not states:break
    assert n%modulus==0
    print("remainders",modulus,len(states),states[:10],flush=True)
    return states

def box_bounds(rows,D):
    n=4*10**18
    def affine(F):
        a,b,c,e=F
        return max(abs(a*x+b*y+c*z+e) for x,y,z in product((0,n),repeat=3))
    H=max(prod(affine(f) for f in fs) for fs in rows.values())
    assert H<=4*n*n
    print("certified divisor",D,"box upper bound for abs(G)",H,flush=True)
    if D>H:
        print("G vanishes for every square triple in [0,4*10^18]^3.",flush=True)


def main():
    rows=rules()
    B=base12()
    print("base12",len(B),flush=True)
    mode = "--direct" in sys.argv[1:]
    args=[int(i) for i in sys.argv[1:] if i not in ("--direct","--full")]
    if "--full" in sys.argv[1:]:
        assert not args
        args=[60,9,25]+[p for p in range(7,98,2) if all(p%d for d in range(2,isqrt(p)+1))]
    moduli=args or [60,9,25,7,11,13,17,19,23]
    failures=[]
    for p in moduli:
        if p in (4,60,9,25):
            holes=small_group(p,rows,B)
        else:
            assert p>=7 and all(p%i for i in range(2,isqrt(p)+1))
            _,holes=(run_direct if mode else run)(p,rows,B)
        if holes:failures.append(p)
    if failures:raise SystemExit("Inconclusive for "+str(failures))
    box_bounds(rows,lcm(*moduli))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Keep assertions enabled")
    main()
