"""Independent comparison for A070251 and A265310. Python 3.11+, standard library."""
from collections import Counter
from math import gcd, isqrt, prod
from bisect import bisect_left, bisect_right

def require(condition, location):
    if not condition:
        raise ArithmeticError(location)

def prime_table(limit):
    sieve = [True] * (limit+1)
    sieve[0] = sieve[1] = False
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            for j in range(p*p, limit+1, p):
                sieve[j] = False
    return [i for i in range(2, limit+1) if sieve[i]]

def direct(limit):
    ps = prime_table(limit)
    prime = set(ps)
    factors = [Counter() for _ in range(limit+1)]
    for q in ps:
        power = q
        while power <= limit:
            for j in range(power, limit+1, power):
                factors[j][q] += 1
            power *= q
    nontrivial = []
    fixed = []
    harmonic = 0
    fact = 1
    checks = 0
    for n in range(1, limit+1):
        before = fact
        fact *= n
        harmonic = harmonic*n + before
        d = 1
        coprime = 1
        exps = Counter()
        for j in range(1, n+1):
            if n % j == 0:
                d *= j
            elif gcd(j,n) == 1:
                coprime *= j
            else:
                exps.update(factors[j])
        u = prod(q**e for q,e in exps.items())
        require(fact == d*coprime*u, (n,"partition"))
        require((n == 1 or before%d == 0) == (u%n == 0), (n,"factorial"))
        if n == 1 or before%d:
            fixed.append(n)
        require((n == fixed[-1]) == (n in (1,8,9) or n in prime or
                (n%2 == 0 and n//2 in prime)), (n,"fixed points"))
        require((max(exps.values(),default=0) <= 1) == (u in (1,6)), (n,"squarefree"))
        if n>1:
            divisors = [j for j in range(1,n+1) if n%j==0]
            gap = max(b-a for a,b in zip(divisors,divisors[1:]))
            rem = 1
            least = 0
            while rem:
                least += 1
                rem = (rem*least)%n
            at_gap = least == gap
            require(at_gap == (u>1 and u%n!=0),(n,"gap"))
            if at_gap:
                checks += 1
                require(fact%(n*n)==0 and fact%(n**3)!=0,(n,"exponent"))
            if n>6:
                require(at_gap == (n not in prime and harmonic%(n*n)!=0),(n,"harmonic"))
        if n == 1 or n in prime:
            require(u == 1, n)
            continue
        p = min(factors[n])
        t = n//p
        s = min((q for q in factors[n] if q != p),default=n+1)
        support = set(ps[:bisect_left(ps,t)])
        if t in prime and p > 2:
            support.add(t)
        require(set(exps) == support, (n,"support"))
        expected = 1 if n==4 else 2 if n==8 or (p==2 and t in prime) else 3 if n==9 else n
        require(gcd(n,u)==expected,(n,"gcd"))
        if t in prime:
            predicted = n==6 or (p>=5 and p<t and
                         bisect_left(ps,t)==bisect_right(ps,p))
        else:
            predicted = (bisect_right(ps,max(t//2,n//s))==bisect_left(ps,t))
            for q in ps[bisect_right(ps,t//2):bisect_left(ps,t)]:
                require(exps[q] == sum(r*q < n for r in factors[n]),(n,q,"valuation"))
        powerful = u>1 and min(exps.values())>=2
        require(predicted == powerful,(n,"powerful"))
        if powerful:
            nontrivial.append(n)
        require((len(exps)==1)==(n==6),(n,"prime power"))
    print("Direct partition, factorization and all criteria through",limit)
    print("Fixed points:",len(fixed))
    print("A074845 indices (including 6):",checks)
    print("Indices of powerful values greater than one:",*nontrivial)

def independent(limit):
    ps = prime_table(limit)
    prime = set(ps)
    count = 0
    # Sieve the divisor count directly, then square the product-of-divisors identity.
    tau = [0]*(limit+1)
    for i in range(1,limit+1):
        for j in range(i,limit+1,i):
            tau[j] += 1
    # For prime powers q^e exactly dividing n, compare q-adic valuations
    # of (n-1)!^2 and n^tau(n). Also test n!^2.
    fails = set()
    for q in ps:
        for n in range(q, limit+1, q):
            e = 0
            m = n
            while m%q==0:
                m//=q
                e+=1
            x = n-1
            v = 0
            while x:
                x//=q
                v+=x
            require(2*(v+e)>=e*tau[n],(n,q))
            if 2*v<e*tau[n]:
                fails.add(n)
    want = (prime | {8,9} | {2*p for p in ps if 2*p<=limit})
    require(fails == want, "large range")
    print("Legendre sieve through",limit,"including the index one:",len(fails)+1)

if __name__ == "__main__":
    direct(4000)
    independent(250000)
