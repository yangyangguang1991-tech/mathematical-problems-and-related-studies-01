"""Check the alternating paths and word bijections on complete small sets."""
from collections import Counter
from itertools import product

def partitions(n, top=None, parity=None, distinct=False):
    if n==0:
        yield ()
        return
    for a in range(min(n,n if top is None else top),0,-1):
        if parity is None or a%2==parity:
            for rest in partitions(n-a,a-distinct,parity,distinct):
                yield (a,)+rest


def ordered(L):
    return tuple(sorted(L, reverse=True))


def conjugate(H):
    return tuple(sum(x>=j for x in H) for j in range(1,max(H,default=0)+1))


def split(X):
    A,B,C=X
    z=sorted([(x//2,False) for x in B]+[(x//2-1,True) for x in C],reverse=True)
    j=len(z)
    S={2*r+1 for r,(_,mark) in enumerate(z) if mark}
    h=tuple(k-sum(x>2*r+1 for x in S) for r,(k,_) in enumerate(z))
    assert ordered(h)==h and min(h,default=0)>=0
    return list(A),j,S,h


def join(A,j,S,h):
    B,C=[],[]
    for r,t in enumerate(h):
        k=t+sum(x>2*r+1 for x in S)
        if 2*r+1 in S:
            C.append(2*k+2)
        else:
            B.append(2*k+1)
    return ordered(A),ordered(B),ordered(C)


def I(X,choice=min):
    A,j,S,h=split(X)
    caller=S|{a for a in A if a<2*j}
    if caller:
        t=choice(caller)
        if t in S:
            S.remove(t)
            A.append(t)
        else:
            S.add(t)
            A.remove(t)
    return join(A,j,S,h)


def J(X):
    A,B,C=X
    b=Counter(B)
    candidates=set(A)|{s for s in b if b[s]%2}
    if not candidates:
        return X
    t=min(candidates)
    L,R=list(A),list(B)
    if b[t]%2:
        R.remove(t)
        L.append(t)
    else:
        L.remove(t)
        R.append(t)
    return ordered(L),ordered(R),C


def boundary(X,typ):
    A,B,C=X
    if typ:
        return tuple(c//2 for c in C),B[::2]
    A,j,S,h=split(X)
    assert not S
    return ordered([2*j]*bool(j)+2*(A+[2*c for c in conjugate(h)]))


def stat(X):
    a,b,c=map(len,X)
    return a+b+2*c,(-1)**b


def walk(X,color,choice=min):
    for _ in range(len(states)+1):
        Y=J(X) if color else I(X,choice)
        if Y==X:
            return X,color
        X=Y
        color=1-color
    raise AssertionError("Path failed to end")


total=paths=common=0
for n in range(21):
    states={(A,B,C) for i in range(n+1) for j in range(n-i+1)
            for A in partitions(i,parity=1) for B in partitions(j,parity=1)
            for C in partitions(n-i-j,parity=0,distinct=True)}
    total+=len(states)
    dest=set()
    for X in states:
        assert join(*split(X))==X
        t,sign=stat(X)
        for f in I,J:
            Y=f(X)
            assert Y in states and f(Y)==X
            if Y!=X:
                assert stat(Y)==(t,-sign)
        if J(X)==X:
            assert sign==1
        if I(X)==X and sign==1:
            paths+=1
            Y,color=walk(X,1)
            common+=Y==X
            assert walk(Y,1-color)==(X,0)
            assert stat(Y)==(t,1 if color else -1)
            assert (Y,color) not in dest
            dest.add((Y,color))
            if boundary(X,0)==(5,5,3,3)+(1,)*8:
                assert boundary(Y,color)==((3,2),(1,))
                assert boundary(*walk(X,1,max))==((3,2,1),())
            if not color and boundary(Y,0)==(3,3,2,2,2):
                assert boundary(X,0)==(3,)*4
    assert dest=={(X,1) for X in states if J(X)==X}|{(X,0) for X in states if I(X)==X and stat(X)[1]<0}
print("Triples, positive endpoints and common fixed points",total,paths,common)


def encode(A):
    w=[]
    while len(A)>1:
        a=A[-1]
        if not a:
            A=tuple(x-2 for x in A[:-1])
            w.append(1)
        elif A[-2]==a+1:
            A=ordered([x-2 for x in A[:-2]]+[2*a-1])
            w.append(1)
        else:
            A=tuple(x-2 for x in A[:-1])+(a-1,)
            w.append(0)
    return tuple(w)+(0,)*A[0]


def decode(w):
    A=(0,)
    for d in reversed(w):
        if d==0:
            A=tuple(x+2 for x in A[:-1])+(A[-1]+1,)
        else:
            z=[x+2 for x in A]
            t=max((x for x in z if x%2),default=0)
            if t:
                z.remove(t)
                z.extend((t//2+1,t//2))
            else:
                z.append(0)
            A=tuple(z)
        assert ordered(set(A))==A and all(x<2*A[-1] for x in A if x%2)
    return A


count=0
for n in range(31):
    for P in partitions(n,distinct=True):
        for A in (P,P+(0,)):
            if not A or any(x>=2*A[-1] for x in A if x%2):
                continue
            w=encode(A)
            assert decode(w)==A and len(A)==sum(w)+1
            assert n==len(w)+sum(2*i+1 for i,b in enumerate(w) if b)
            assert n==sum(w)*(sum(w)+1)+sum(1+2*sum(w[i:]) for i,b in enumerate(w) if not b)
            count+=1
for j in range(13):
    for w in product(range(2),repeat=j):
        assert encode(decode(w))==w
assert encode((10,8,5,4,3))==(1,0,1,1,1,0,0,0)
print("Restricted partitions through 30, words through length 12",count,2**13-1)
