"""Check the progression gcd and the two factored witnesses without expanding huge powers."""
from math import gcd, comb, prod, factorial, isqrt
from functools import lru_cache
if not __debug__:
    raise SystemExit("Enable assertions.")

@lru_cache(None)
def factors(m):
    data={}
    for p in range(2,isqrt(m)+1):
        while m%p==0:
            data[p]=data.get(p,0)+1
            m//=p
    if m>1:
        data[m]=1
    return data

def prime_in_class(A,B,M,base,power):
    for q in range(max(A,B,2)+1,100000):
        if factors(q)=={q:1} and base*pow(q,power,M)%M==B%M:
            return q
    raise RuntimeError((A,B,M,base,power))

def test(k,A,B,counts):
    G=gcd(A,B)
    M=A//G
    free={p:a for p,a in factors(A).items() if G%p**a==0}
    D=G//prod(p**a for p,a in free.items())
    def H(e):
        return comb(e+k-1,k-1)
    fixed=prod(H(e) for e in factors(D).values())
    # Enumerate all divisor roots and compare against the prime-by-prime test.
    powers=[h for h in range(1,k+1) if k%h==0 and
            any((pow(z,h,M)-B//D)%M==0 for z in range(M))]
    d=max(powers)
    assert powers==[h for h in range(1,k+1) if d%h==0]
    U=k*fixed//d
    e=0
    modulus=1
    for p,s in factors(k).items():
        f=max(s+1,factors(factorial(k))[p])
        t=p**f
        j=factors(d).get(p,0)
        e+=modulus*((p**j-e)*pow(modulus,-1,t)%t)
        modulus*=t
    order=sum(gcd(z,M)==1 for z in range(M))
    for p in factors(order):
        if k%p:
            e+=modulus*((1-e)*pow(modulus,-1,p)%p)
            modulus*=p
    e=e or modulus
    assert gcd(e//d,order)==1
    assert e%d==0 and gcd(H(e),k)==k//d
    def value(a,power):
        # Work modulo A directly, including its nonunit part.
        base=D*prod(pow(p,a*u,A) for p,u in free.items())%A
        q=prime_in_class(A,B,A,base,power)
        assert base*pow(q,power,A)%A==B%A
        return H(power)*prod(H(a*u) for u in free.values())
    first=value(factorial(k),e)
    second=value(first*factorial(k-1),1)
    assert fixed*gcd(first,second)==U
    counts[0]+=1
    counts[1]+=int(bool(free))
    counts[2]+=int(1<d<k)
    return U

def check(limit=64):
    n=limit*130
    # Iterated divisor convolution supplies small d_k independently of binomial products.
    seq=[0]+[1]*n
    counts=[0,0,0]
    short=queries=0
    for k in range(2,13):
        new=[0]*(n+1)
        for i in range(1,n+1):
            for j in range(i,n+1,i):
                new[j]+=seq[i]
        seq=new
        for A in range(1,limit+1):
            for B in range(1,limit+17):
                prediction=test(k,A,B,counts)
                current=0
                for j in range(128):
                    val=seq[A*j+B]
                    assert val%prediction==0
                    current=gcd(current,val)
                    queries+=1
                short+=int(current==prediction)
    print("Witness pairs, free supports, proper intermediate powers",*counts)
    print("Convolution values, prefix gcd matches, strict multiples",queries,short,counts[0]-short)
check()
