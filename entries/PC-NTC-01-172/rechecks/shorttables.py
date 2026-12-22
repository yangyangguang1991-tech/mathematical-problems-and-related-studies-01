"""Independent tests using ordinary integer inputs, with no pair-state update."""
from math import gcd
from collections import Counter
from itertools import product

def forward(L,m,r,x):
    if x%L:
        return (m*x+r[x%L])//L
    return x//L

def simple_word(L,m,r,c,limit):
    for x in range(L**limit):
        a,z=x,x+c
        k=0
        for n in range(1,limit+1):
            k+=int(a%L!=0)-int(z%L!=0)
            a,z=forward(L,m,r,a),forward(L,m,r,z)
            if k==0 and a==z:
                return x,n
    raise AssertionError((L,m,r,c))

def verify(L,m,r,c,x,n):
    for w in (0,1,-1):
        a=x+w*L**n
        z=a+c
        left=right=0
        for _ in range(n):
            left+=int(a%L!=0)
            right+=int(z%L!=0)
            a,z=forward(L,m,r,a),forward(L,m,r,z)
        assert a==z and left==right

def run():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    count=Counter()
    kinds=Counter()
    for L in range(3,15):
        for m in range(2,2*L):
            if gcd(L,m)>1 or m**(L-1)>=L**L:
                continue
            for w in product((0,1),repeat=L-1):
                r=(0,)+tuple((-m*j)%L-L*w[j-1] for j in range(1,L))
                count['tables']+=1
                d=gcd((L-1)*r[1],*(t-r[1] for t in r[2:]))
                while gcd(d,L*m)>1:
                    d//=gcd(d,L*m)
                if min(m*j+r[j] for j in range(1,L))<=1:
                    count['outside positivity']+=1
                if d==1:
                    x,n=simple_word(L,m,r,1,5)
                    verify(L,m,r,1,x,n)
                    count['adjacent']+=1
                    kinds[n]+=1
                for c in range(2,L):
                    if c%d:
                        continue
                    if forward(L,m,r,c)==forward(L,m,r,-c)==0:
                        count['both zero']+=1
                        assert any(abs(forward(L,m,r,j+c)-forward(L,m,r,j))<c
                                   for j in range(1,L) if (j+c)%L)
                    if (L,m,c)==(3,5,2):
                        x,n=simple_word(L,m,r,2,4)
                        verify(L,m,r,2,x,n)
    print("Full signed tables 3 through 14",sorted(count.items()))
    print("First witness found by input order",sorted(kinds.items()))

def boundary():
    for m in range(2,80):
        L=2*m+1
        r=(0,)+tuple(L*((j+1)//2 if j%2 else j//2-1)-m*j for j in range(1,L))
        assert set(r[1:])=={s*v for v in range(m+1,2*m+1) for s in (1,-1)}
        # 2 -> 3 makes distance two. The next low digits are 0 and
        # the indices of the corrections -(2m-1), -(m+2), m+1.
        x=0
        for i,j in enumerate([2,0,r.index(1-2*m),r.index(-m-2),r.index(m+1)]):
            y=x
            k=0
            for _ in range(i):
                k+=int(y%L!=0)
                y=forward(L,m,r,y)
            x+=L**i*((j-y)*pow(m,-k,L)%L)
        verify(L,m,r,1,x,5)
    print("Exceptional alternating words",78)

if __name__=="__main__":
    boundary()
    run()
