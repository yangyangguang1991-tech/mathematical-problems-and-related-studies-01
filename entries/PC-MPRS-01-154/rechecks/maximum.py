"""All odd multipliers q >= 5 and all nonzero integer offsets.

The finite graph only improves an analytic bound. Every omitted successor
keeps its analytic upper bound. All stored values are ceilings.
"""
from fractions import Fraction as F
from math import isqrt

S=1<<23

def cube_ceil(x):
    # Smallest nonnegative integer whose cube is at least x.
    if not x:
        return 0
    y=1<<((x.bit_length()+2)//3)
    while True:
        t=(2*y+(x-1)//(y*y))//3
        if t>=y:
            return y+1
        y=t
        if not y:
            return 1

def bound(q,num,den):
    """Upper bound in units of 1/S on V(num/den)."""
    assert num>=0 and den>0
    if q==5:
        if num<=den:
            return S
        t=(3*den*S**3-1)//(2*num+den)+1
        k=cube_ceil(t)
        assert (k-1)**3<t<=k**3
        return k
    if 5*num<=2*den:
        return S
    k=isqrt((9*den*S**2-1)//(10*num+5*den))+1
    assert (k-1)**2*(10*num+5*den)<9*den*S**2<=k*k*(10*num+5*den)
    return k

def scalar(n,x,d):
    if x==0:
        return S<<n
    if n==0:
        return bound(19,x,d)
    return scalar(n-1,x,2*d)+scalar(n-1,max(0,19*x-d),2*d)

def graph(q):
    H,L,b,C=(12000,10,3,250) if q==5 else (
             (11000,7,3,32) if q==7 else (1600,5,5,32))
    powers=[q**h for h in range(L+3)]
    lookup={}
    nodes=[]
    upper=[]
    def encode(h,D):
        if not h:
            D=abs(D)
        assert h>=0 and (h or D)
        key=(h,D)
        if key in lookup:
            return lookup[key]
        Q=powers[h]
        den=Q*(q-2)
        num=max(Q*(Q-(q-2)*D),1+(q-2)*D)
        u=bound(q,num,den)
        if h>L or num*(b**h if D>0 else 1)>H*den:
            return -u
        idx=len(nodes)
        nodes.append(key)
        lookup[key]=idx
        upper.append(u)
        return idx
    ret=encode(2,(q+1)//2)
    starts=[encode(0,c) for c in range(1,C+1)]
    arcs=[]
    i=0
    while i<len(nodes):
        h,D=nodes[i]
        if (h,D)==(1,1):
            pair=(-S,-S)
        elif D%2==0:
            pair=(encode(h,D//2),encode(h,(q*D+1-powers[h])//2))
        else:
            x=encode(h+1,(q*D+1)//2)
            y=encode(h-1,(D-powers[h-1])//2) if h else encode(1,(1-q*D)//2)
            pair=x,y
        arcs.append(pair)
        i+=1
    assert len(nodes)==len(arcs)
    for sweep in range(64):
        for idx in range(len(nodes)-1,-1,-1):
            p,r=arcs[idx]
            a=upper[p] if p>=0 else -p
            bval=upper[r] if r>=0 else -r
            w=(a+bval+1)//2
            if w<upper[idx]:
                upper[idx]=w
    def val(i):
        return upper[i] if i>=0 else -i
    # Independent local tests. None of the update history or the stored arcs
    # is used to verify the resulting system of upper bounds.
    def analytic(h,D):
        Q=q**h
        den=Q*(q-2)
        num=max(1+(q-2)*D,Q*Q-den*D)
        w=bound(q,num,den)
        a,b,p=(3*den,2*num+den,3) if q==5 else (9*den,10*num+5*den,2)
        if w<S:
            assert 0<w and b*w**p>=a*S**p
        else:
            assert w==S
        return w
    def retrieve(h,D):
        pos=lookup.get((h,D))
        return analytic(h,D) if pos is None else upper[pos]
    def step(x):
        return (q*x+1)//2 if x%2 else x//2
    assert retrieve(1,1)==S
    for (h,D),idx in lookup.items():
        w=upper[idx]
        assert 0<=w<=S
        if w>=analytic(h,D):
            continue
        # Work with actual representatives before and after one iteration.
        total=0
        for x in (0,1):
            y=q**h*x+D
            k=h+(y%2)-(x%2)
            u,v=step(x),step(y)
            if k<0:
                k=-k
                u,v=v,u
            E=v-q**k*u
            total+=retrieve(k,E if k else abs(E))
        assert 2*w>=total
    assert retrieve(2,(q+1)//2)==val(ret)
    assert all(retrieve(0,c)==val(i) for c,i in enumerate(starts,1))
    print("Local inequalities verified",q,len(nodes),flush=True)
    denom=2*S-val(ret)
    assert denom>=S
    allstarts=[(val(i),c) for c,i in enumerate(starts,1) if q!=7 or c!=1]
    allstarts.append((bound(q,C+1,1),C+1))
    p,c=max(allstarts)
    assert 200*p<19*denom
    print("q",q,"states",len(nodes),"return ceiling",val(ret),
          "other-offset bound",F(p,denom),"largest label",c,flush=True)
    if q==7:
        p=val(starts[0])
        assert 8*p<denom and p==2013488
        print("Upper bound for (7,1)",F(p,denom))

def lower():
    # Independent direct iteration of every residue, with no graph pruning.
    n=18
    hits=0
    for x in range(1<<n):
        u,v=x,x+1
        k=0
        for t in range(n):
            if u&1:
                u=7*u+1
                k+=1
            if v&1:
                v=7*v+1
                k-=1
            u//=2
            v//=2
            if u==v and k==0:
                hits+=1
                break
    assert hits==27811 and 10*hits>1<<n
    print("Lower bound for (7,1)",hits,1<<n,F(hits,1<<n))

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for p,a,b,u in [(3,3,2,1145),(3,3,5,844),(3,2,1,1260),(3,2,5,737),
                    (2,9,7,1134),(2,9,14,802),(2,2,1,1415),(2,2,7,535)]:
        assert b*u**p>a*1000**p
    lower()
    for q in range(5,19,2):
        graph(q)
    x=F(scalar(18,1,1),S<<18)
    assert x<F(19,200)
    print("All odd q >= 19",x)
    print("Separated maximum verified")

if __name__=="__main__":
    main()
