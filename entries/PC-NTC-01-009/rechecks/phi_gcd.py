"""Exact residue tests and comparisons with finite totient gcds."""
from math import gcd
from collections import Counter
if not __debug__:
    raise SystemExit("Enable Python assertions.")
N=200000
phi=list(range(N+1))
primes=[]
for p in range(2,N+1):
    if phi[p]!=p:
        continue
    if p<=200:
        primes.append(p)
    for j in range(p,N+1,p):
        phi[j]-=phi[j]//p

def finish(M,G,S,b,positive,value):
    # Explicit smooth products, then zero, one or two new prime factors.
    reps={1%M:1}
    for p in S:
        for h in list(reps.values()):
            t=h*p
            while t%M not in reps:
                reps[t%M]=t
                t*=p
    least={}
    for q in range(193,N+1):
        if phi[q]!=q-1 or gcd(q,M)!=1:
            continue
        row=least.setdefault((q%M,q%4),[])
        if len(row)<2:
            row.append(q)
        if q>8000:
            break
    goal=positive*phi[G]
    def add(x,s):
        nonlocal value
        if x>=b and x%M==b%M:
            assert s%goal==0
            value=gcd(value,s)
        return value==goal
    for h in reps.values():
        if S:
            u=S[0]
            while u%M!=1%M:
                u*=S[0]
            while h<b:
                h*=u
        for z in (h,2*h) if G%2 else (h,):
            if add(z,phi[G]*h):
                return
        t=b*pow(h,-1,M)%M
        for (r,a),qs in least.items():
            q=qs[0]
            if r==t and add(h*q,phi[G]*h*(q-1)):
                return
            if r*r%M==t and add(h*q*q,phi[G]*h*q*(q-1)):
                return
            w=t*pow(r,-1,M)%M
            for z in (1,3):
                for u in least.get((w,z),[]):
                    if q!=u and add(h*q*u,phi[G]*h*(q-1)*(u-1)):
                        return
    raise AssertionError((M,G,S,b,positive,value))
stats=Counter()
extra=0
for A in range(1,161):
    for B in range(1,193):
        G=gcd(A,B)
        M,b=A//G,B//G
        S=[p for p in primes if p!=2 and G%p==0 and M%p]
        H={1%M}
        for p in S:
            more=set()
            for t in H:
                r=t
                while r not in more:
                    more.add(r)
                    r=r*p%M
            H=more
        C={b*v%M for v in H}
        squares={z*z%M for z in range(M)}
        zero={1}
        if A%2:
            zero.add(2)
        small=any(u%M in C and (S or u>=b) for u in zero)
        both=any(u%M in C or -u%M in C for u in zero)
        positive=1 if small else 2 if M%4 or C&squares or any(v%4==3 for v in C) else 4
        twosided=1 if both else 2
        assert positive%twosided==0
        observed=0
        for j in range(1024):
            observed=gcd(observed,phi[A*j+B])
            assert observed%(positive*phi[G])==0
            if observed==positive*phi[G]:
                break
        stats[positive,twosided,observed==positive*phi[G]]+=1
        if observed!=positive*phi[G]:
            finish(M,G,S,b,positive,observed)
            extra+=1
        for j in range(-64,65):
            u=abs(A*j+B)
            assert not u or phi[u]%(twosided*phi[G])==0
print("Positive and two-sided factors, prefix match, count")
for x,n in sorted(stats.items()):
    print(*x,n)
print("Strict prefix gcds brought to equality by additional terms",extra)
assert phi[3]==2 and phi[5]==4
