"""Direct checks on clocks, binary prefixes and the reversal in the Syracuse offset."""
from collections import Counter
from itertools import combinations
from math import comb

def first(n,Y):
    z=n
    k=h=q=0
    while z>Y and h<10000:
        if z%2:
            z=3*z+1
            q+=1
            h+=1
        z//=2
        k+=1
        h+=1
    assert h<10000 or z<=Y
    if z!=Y or not h:
        return None
    a=n
    for _ in range(h):
        assert a>Y
        a=3*a+1 if a%2 else a//2
    assert a==Y and k+q==h
    return h,k,q

def check_tags():
    for x in (2338,2358,2402):
        for j in range(4):
            assert first(x+j,1)==(58,40,18)
    print("12 direct arrivals", (58,40,18))
    for Y in (1,2,3,4,5,7,8,11,16,17):
        tags=[first(n,Y) for n in range(1,4097)]
        if Y%3==0:
            assert all(t is None or (t[2]==0 and n==Y*2**t[0]) for n,t in enumerate(tags,1))
        tally=[]
        for w in [1,2,4,8,16]:
            freq=Counter(tags[i]for i in range(len(tags)+1-w)
                         if tags[i] and all(u==tags[i] for u in tags[i:i+w]))
            tally.append((sum(freq.values()),max(freq.values(),default=0)))
        print("Target",Y,"block totals and largest cell",tally)

def prefix(L):
    for n in range(1,L+1):
        words=set()
        for x in range(2**n):
            y=x
            q=A=0
            word=0
            for j in range(n):
                if y%2:
                    q+=1
                    A=3*A+2**j
                    word+=2**j
                    y=(3*y+1)//2
                else:
                    y//=2
            assert 2**n*y==3**q*x+A
            words.add(word)
        assert len(words)==2**n
    print("Binary words",2**(L+1)-2)

def mixed(k,s):
    # Realize each positive composition by a distinct odd class modulo 2^(s+1).
    m=3**k
    classes=[]
    for cuts in combinations(range(1,s),k-1):
        u=(0,)+cuts+(s,)
        v=[u[i+1]-u[i]for i in range(k)]
        B=sum(3**i*pow(2,-(s-u[k-i-1]),m) for i in range(k))%m
        A=sum(3**(k-i-1)*2**u[i] for i in range(k))
        x=((2**s-A)*pow(m,-1,2**(s+1)))%2**(s+1)
        assert x%2
        z=x
        for a in v:
            z,r=divmod(3*z+1,2**a)
            assert not r and z%2
        assert z%m==B and z*2**s==m*x+A
        classes.append(x)
    assert len(set(classes))==len(classes)==comb(s-1,k-1)
    return len(classes)

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    check_tags()
    prefix(15)
    print("Positive compositions",sum(mixed(k,s) for k in range(1,8) for s in range(k,17)))

if __name__=="__main__":
    main()
