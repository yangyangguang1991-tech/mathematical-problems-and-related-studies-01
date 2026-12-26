"""Rational checks and direct integer replay of sample reduction words."""
from fractions import Fraction as Q
from math import gcd
from random import Random

def constants():
    beta,alpha=Q(1,2**21),Q(1,2**18)
    assert 3*Q(3,100)/20480-beta > alpha
    assert alpha-beta > Q(1,2**19)
    assert Q(1,128*1023) > alpha
    assert Q(1,4)+Q(1,1024) < Q(251,1000)
    assert 1-Q(251,4000) > Q(10,11)
    assert 2*((Q(1,264)-Q(1,320))/Q(251,1000))**2 > Q(1,100000)
    assert Q(1,640)-Q(36,100)/256 == Q(1,6400)
    # log(2) > 1/2 by integration and e > 8/3 by the power series.
    assert Q(5,8)/6400-2*beta > Q(1,12000)
    assert Q(3,100) < Q(1,27)
    assert Q(24,900) > Q(1,40)
    assert Q(1,256)-Q(1,1024) == Q(3,1024)
    print("Uniform bounds verified by rational arithmetic.")

def sample(L,m,B,rng):
    assert gcd(L,m)==1 and m**(L-1)<L**L
    R=[0]
    for j in range(1,L):
        b=min(B,(m*j-1)//L)
        if B<=12:
            allowed=[z for z in range(-L*B+1,L*B) if (m*j+z)%L==0 and m*j+z>1]
            assert allowed==[(-m*j)%L+L*u for u in range(-b,B)]
        R.append((-m*j)%L+L*rng.randrange(-b,B))
    g=(L-1)*R[1]
    for z in R[1:]:
        g=gcd(g,z-R[1])
    while gcd(g,L*m)>1:
        g//=gcd(g,L*m)
    N=max(1,max(map(abs,R))*(L+1)//(L*L-m))
    return R,g,N

def step(y,L,m,R):
    j=y%L
    return ((m if j else 1)*y+R[j])//L

def find_words(L,m,R,N):
    # Reverse search permits intermediate differences larger than N.
    from collections import defaultdict,deque
    cap=4*N+8
    pred=defaultdict(list)
    for c in range(-cap,cap+1):
        if c==0:
            continue
        for a in range(L):
            b=(a+c)%L
            if bool(a)==bool(b):
                v=step(a+c,L,m,R)-step(a,L,m,R)
                if abs(v)<=cap:
                    pred[v].append((c,a))
    start={0:(0,0)}
    todo=deque([0])
    while todo:
        v=todo.popleft()
        y,n=start[v]
        for c,a in pred[v]:
            if c in start:
                continue
            u=(y-step(a,L,m,R))*pow(m if a else 1,-1,L**n)%(L**n)
            x=a+L*u
            start[c]=x,n+1
            todo.append(c)
    count=0
    for c in range(1,N+1):
        if c not in start:
            continue
        x,n=start[c]
        for r in (-2,0,1):
            a=x+L**n*r
            b=a+c
            for _ in range(n):
                assert bool(a%L)==bool(b%L)
                a=step(a,L,m,R)
                b=step(b,L,m,R)
            assert a==b
        count+=1
    return count

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    constants()
    rng=Random(1423148)
    for L,m,B,n in [(3,2,3,50),(7,8,4,50),(16,17,12,30),(35,36,40,20),
                    (71,17,256,4),(101,102,1024,2)]:
        total=successful=words=0
        for _ in range(n):
            R,d,N=sample(L,m,B,rng)
            k=find_words(L,m,R,N)
            if k==N:
                assert d==1
                successful+=1
            total+=N
            words+=k
        print((L,m,B),"complete samples",successful,"of",n,"positive differences replayed",words,"of",total)
    print("A missing word in this bounded same-branch search is inconclusive.")

if __name__=="__main__":
    main()
