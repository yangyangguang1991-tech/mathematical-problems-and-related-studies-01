"""Two independent checks of the classifications for 4, 8 and 16."""
from math import isqrt


def primes(limit):
    return [p for p in range(5,limit+1) if all(p%d for d in range(2,isqrt(p)+1))]


def ordinary(N):
    shifts = sorted((j*(3*j-1)//2,(-1)**abs(j))
                    for j in range(-isqrt(N)-1,isqrt(N)+2) if j)
    P = [1]
    for n in range(1,N+1):
        v = 0
        for s,t in shifts:
            if s>n:
                break
            v -= t*P[n-s]
        P.append(v)
    return P,shifts


def regular(P,terms,k):
    B = P.copy()
    for s,t in terms:
        if k*s>=len(B):
            break
        for n in range(k*s,len(B)):
            B[n] += t*P[n-k*s]
    return B


def weighted(N):
    F = [0]*(N+1)
    top = 24*N+7
    for x in range(1,isqrt(top)+1,2):
        if x%3 == 0:
            continue
        a = 1 if x%24 in (1,5,19,23) else -1
        for y in range(1,isqrt((top-x*x)//6)+1,2):
            b = 1 if y%8 in (1,7) else -1
            F[(x*x+6*y*y-7)//24] += a*b
    return F


def sign(p):
    r = p%24
    if r in (13,23):
        return 1
    if r in (17,19):
        return -1
    if r in (5,7):
        return 0
    c = 1 if r==1 else 2
    tests = set()
    for b in range(1,isqrt(c*p//6)+1):
        a = isqrt((p-(6//c)*b*b)//c)
        if c*a*a+(6//c)*b*b == p:
            tests.add(-1 if (b%4==2 if r==1 else a%4==0) else 0)
    assert len(tests)==1
    return tests.pop()


def main():
    N = 12000
    P,terms = ordinary(N)
    B = {k:regular(P,terms,k) for k in (4,8,16)}
    F = weighted(N)
    assert (B[8][84],B[8][105]) == (14245727,161284907)
    assert all((u-v)%4==0 for u,v in zip(B[8],F))
    # An ordinary partition dynamic program that omits multiples.
    for k in B:
        a = [1]+[0]*300
        for part in range(1,len(a)):
            if part%k:
                for n in range(part,len(a)):
                    a[n] += a[n-part]
        assert a == B[k][:len(a)]
    S = [0]*(8*N+6)
    for d in range(1,len(S),2):
        t = 1 if d%4==1 else -1
        for j in range(d,len(S),2*d):
            S[j] += t
    for n in range(N+1):
        assert (B[4][n]-S[8*n+1])%4==0
        assert (2*B[16][n]-S[8*n+5])%4==0
    print('Three coefficient identities through',N)
    print('b8(84) and b8(105):',B[8][84],B[8][105])
    for k,mod in ((4,4),(8,2),(8,4),(16,2)):
        valid = failed = checked = 0
        for p in primes(113):
            delta = (k-1)*(p*p-1)//24
            if k==4:
                s = 1 if p%4==3 else (-1 if p%8==5 else 0)
            if k==8:
                s = int(p%24!=7) if mod==2 else sign(p)
            if k==16:
                s = int(p%8!=5)
            nonzero = False
            for i,n in enumerate(range(delta,N+1,p)):
                if s:
                    assert (B[k][n]-(0 if i%p else s*B[k][i//p]))%mod==0
                    checked += 1
                elif i%p and B[k][n]%mod:
                    nonzero = True
            if s:
                valid += 1
            else:
                assert nonzero,(k,p,mod)
                failed += 1
        print('k, modulus, admissible primes, excluded primes, comparisons:',
              k,mod,valid,failed,checked)
    print('Prime range: 5 through 113')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main()
