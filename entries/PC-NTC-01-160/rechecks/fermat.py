"""Exact finite enumeration for multipliers 2**j + 1. No external packages."""
from collections import Counter

def templates(j):
    return {((2,0),(2*j-2,1),(3*j-1,j),(4*j-2,2*j-2)),
            ((2,0),(j,1),(j+1,j+2),(4*j,2*j))}

def replay(q,pairs):
    n=1+max(pairs[-1])
    mod=1<<n
    x=-sum((1<<a)*pow(q,-i,mod) for i,(a,b) in enumerate(pairs,1))%mod
    u,v=x,x+1
    left,right=[],[]
    for t in range(n):
        if u%2:
            left.append(t)
            u=q*u+1
        if v%2:
            right.append(t)
            v=q*v+1
        u//=2
        v//=2
        assert (u==v)==(t+1==n)
    assert tuple(zip(left,right))==pairs and len(left)==len(right)
    return n,x,u,len(left)

def capacity(j,seq,end,threshold,budget):
    # How many more markers are needed to make every gap shorter than threshold?
    r={0,j,end}
    for x,y in seq:
        r.update((x%j,y%j))
    s=sorted(r)
    need=sum((b-a-1)//(threshold-1) for a,b in zip(s,s[1:]))
    return need<=budget

def window(j):
    q=2**j+1
    U=1<<(5*j-3)
    H=U>>j
    G=H>>j
    counts=[0]*7
    wins=set()
    expect=templates(j)

    def visit(S,X,Y,w):
        d=len(w)
        counts[d]+=1
        if not S:
            assert w in expect
            wins.add(w)
            return
        assert d<6, (j,w)
        if j!=99 and not capacity(j,w,j-3,8,2*(6-d)):
            return
        W=q*S
        V=S&-S
        if abs(W)<H:
            A=1<<max(X,Y).bit_length()
            while A<min(V,G):
                l=A.bit_length()-1
                visit(W,A,A,w+((l,l),))
                A*=2
        if V>=G:
            return
        for sign,oldlarge,oldsmall in ((1,X,Y),(-1,Y,X)):
            if oldsmall>=V:
                continue
            target=sign*W+V
            A=1<<max(oldlarge,V,target-H).bit_length()
            stop=min(U,target+H)
            while A<stop:
                R=target-A
                if R<0 and A>=G:
                    break
                if sign*R!=2*S:
                    x,y=(A,V) if sign==1 else (V,A)
                    visit(sign*R,x,y,w+((x.bit_length()-1,y.bit_length()-1),))
                A*=2
    visit(1,0,0,())
    if j==99:
        assert wins==expect and counts==[1,585,85745,8085440,479437,315,0],counts
    return counts

def bounded_weight(j):
    q=2**j+1
    U=1<<(8*j)
    C=[(2**(2*j*i)-1)//q for i in range(1,4)]
    wins=set()
    count=[0]*4
    table=templates(j)

    def visit(S,X,Y,w):
        d=len(w)
        count[d]+=1
        V=S&-S
        W=q*S
        # Test the final unequal pair at every nonterminal prefix.
        A=abs(W)+V
        if A<U and (A&(A-1))==0:
            x,y=(A,V) if S>0 else (V,A)
            if x>X and y>Y:
                row=w+((x.bit_length()-1,y.bit_length()-1),)
                assert row in table,(j,row)
                wins.add(row)
        if d==3:
            return
        if j!=48 and not capacity(j,w,j,6,2*(4-d)):
            return
        if d<2:
            A=1<<max(X,Y).bit_length()
            while A<min(V,U):
                i=A.bit_length()-1
                visit(W,A,A,w+((i,i),))
                A*=2
        if V>=U:
            return
        for sign,oldlarge,oldsmall in ((1,X,Y),(-1,Y,X)):
            if oldsmall>=V:
                continue
            D=sign*W+V
            assert D
            lo=max(V,oldlarge)
            if d==2:
                # Necessary condition D = A + f * 2^w, f = +/- C_i.
                m=D&-D
                choices={m}
                for c in C:
                    for f in (c,-c):
                        a=D-f*m
                        if lo<a<U and not (a&(a-1)):
                            choices.add(a)
                        a,rem=divmod(D,1+f)
                        if rem==0 and lo<a<U and not (a&(a-1)):
                            choices.add(a)
            else:
                choices=(1<<l for l in range(lo.bit_length(),8*j))
            for A in choices:
                if lo<A<U and D!=A:
                    x,y=(A,V) if sign==1 else (V,A)
                    visit(sign*(D-A),x,y,w+((x.bit_length()-1,y.bit_length()-1),))
    visit(1,0,0,())
    if j==48:
        assert wins==table
    return count

def small(j):
    q=2**j+1
    for n in range(1,15):
        rows=[]
        for x in range(1<<n):
            u,v=x,x+1
            a=b=0
            for t in range(n):
                if u%2:
                    u=q*u+1
                    a+=1
                if v%2:
                    v=q*v+1
                    b+=1
                u//=2
                v//=2
            if u==v and a==b:
                rows.append((n,x,u,a))
        if rows:
            return rows
    raise AssertionError(j)

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    rows=[small(j) for j in range(1,5)]
    assert rows==[[(3,4,2,1)],[(11,909,278,4)],[(11,771,275,3),(11,1804,5783,4)],[(13,5624,57350,4)]]
    print("Small cases",rows,flush=True)
    for j in range(5,100):
        assert sorted(replay(2**j+1,w)[0] for w in templates(j))==[4*j-1,4*j+1]
    for bound,func in [(99,window),(48,bounded_weight)]:
        total=Counter()
        for j in range(bound,4,-1):
            counts=func(j)
            if j==bound:
                print(func.__name__,"representative",j,counts,flush=True)
            else:
                total.update(dict(enumerate(counts)))
        print(func.__name__,"smaller representatives", [total[i] for i in range(len(counts))],flush=True)
    print("Both classifications verified.")

if __name__=="__main__":
    main()
