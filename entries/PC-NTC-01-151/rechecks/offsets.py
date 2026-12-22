"""Compare the proposed three terms with exhaustive prefix trees."""
from collections import Counter

def certificates(j, c, N):
    # Compute all first classes. Work directly with the necessary
    # bounds on the remaining signed sum and its 2-adic valuation.
    q=(1<<j)-1
    H=1<<(N-j)
    U=1<<N
    nodes=0
    wins=[]
    def visit(s,x,y,pairs):
        nonlocal nodes
        nodes+=1
        if s==0:
            wins.append(pairs)
            return
        h=s&-s
        if h<=min(x,y):
            return
        z=q*s
        if -H<z<H:
            b=max(1,2*max(x,y))
            while b<min(h,H):
                visit(z,b,b,pairs+((b,b),))
                b*=2
        if h>=H:
            return
        for sign in (1,-1):
            a,b=(x,y) if sign==1 else (y,x)
            if b>=h:
                continue
            r=sign*z+h
            u=max(2*a,2*h,1<<max(0,r-H).bit_length())
            while u<min(r+H,U):
                A,B=(u,h) if sign==1 else (h,u)
                w=z+B-A
                if (A<H or w>=0) and (B<H or w<=0):
                    visit(w,A,B,pairs+((A,B),))
                u*=2
    visit(c,0,0,())
    return nodes,wins

def replay(j,c,pairs):
    q=(1<<j)-1
    n=max(pairs[-1]).bit_length()
    u=-sum(A*pow(q,-i,1<<n) for i,(A,B) in enumerate(pairs,1))%(1<<n)
    v=u+c
    x=[]
    y=[]
    for i in range(n):
        if u&1:
            x.append(1<<i)
            u=q*u+1
        if v&1:
            y.append(1<<i)
            v=q*v+1
        u//=2
        v//=2
        assert (u==v and len(x)==len(y))==(i==n-1)
    assert len(x)==len(y)==len(pairs)
    assert tuple(zip(x,y))==pairs
    return n

def expected(j,c):
    a=(c&-c).bit_length()-1
    m=c>>a
    if m==1:
        return Counter({j+1+a:1,2*j+a:1,2*j+1+a:1,3*j-1+a:1,
                        3*j+a:1,3*j+1+a:1+a,3*j+2+a:1})
    if m&(m+1)==0:
        return Counter({3*j+1+a+m.bit_length():1})
    return Counter()

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for j in (16,20,24,32):
        N=3*j+8
        total=hits=0
        for c in range(1,65):
            nodes,rows=certificates(j,c,N)
            seen=Counter(replay(j,c,row) for row in rows)
            assert seen==expected(j,c),(j,c,seen,expected(j,c))
            total+=nodes
            hits+=len(rows)
        print("j",j,"horizon",N,"offsets 1 to 64","nodes",total,"classes",hits)
    print("Every first time and multiplicity agreed. All classes passed direct replay.")
