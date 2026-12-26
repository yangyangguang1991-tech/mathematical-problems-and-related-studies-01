"""Count all first balanced mergers up to T by a forced all-even suffix.
Use only ordinary integer operations. For this proof the initial offset is one.
The depth-first search has no size truncation, heuristic or floating-point test.
"""
from first_hits import next_step
import sys,json

def order(q):
    assert q>1 and q%2
    r=1
    while pow(2,r,q)!=1:r+=1
    return r

def certify(q,x,n):
    y=x+1;u=[];w=[]
    assert 0<=x<2**n
    for i in range(n):
        if x%2:u.append(i);x=(q*x+1)//2
        else:x//=2
        if y%2:w.append(i);y=(q*y+1)//2
        else:y//=2
        assert (x==y and len(u)==len(w))==(i+1==n)
    assert (u[-1]-w[-1])%order(q)==0
    return dict(value=x,k=len(u),left=u,right=w)

def lift_word(q,n,word):
    x=0;y=1;root=0
    l=r=1
    assert word.bit_length()==n+1
    for i in range(n):
        a=x if (l,x)<(r,y) else y
        if a%2!=(word>>(n-1-i))%2:
            root+=1<<i;x+=l;y+=r
        if x%2:l*=q;x=(q*x+1)//2
        else:x//=2
        if y%2:r*=q;y=(q*y+1)//2
        else:y//=2
    assert x==y and l==r
    return root

def tally(q,T):
    r=order(q)
    powers=[q**i for i in range(T+1)]
    counts=[0]*(T+1)
    roots=[]
    todo=[(0,1,1)]
    scanned=0
    while todo:
        h,d,w=todo.pop()
        t=w.bit_length()-1
        if t>=T-r:continue
        for j in (0,1):
            H,D,_=next_step(q,h,d,j)
            W=2*w+j
            scanned+=1
            if H==D==0:continue
            if t+1<T-r:todo.append((H,D,W))
            # Test for a FIRST hit at t+1+r. Before these r steps the
            # high-count side is prescribed even for all remaining steps.
            if H<1 or H>r:continue
            for i in range(r):
                a=D%2
                W=2*W+a
                D=(D-a*powers[H-1])//2
                H-=a
                if not H:break
            if H==D==0 and i+1==r:
                n=t+1+r
                counts[n]+=1
                root=lift_word(q,n,W)
                roots.append(dict(n=n,x=root,word=bin(W)[3:],**certify(q,root,n)))
    assert len(set((a["n"],a["x"]) for a in roots))==sum(counts)
    roots.sort(key=lambda a:(a["n"],a["x"]))
    return dict(q=q,order=r,T=T,scanned=scanned,counts=counts,roots=roots)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    for q,T in ([(25,37),(29,47)] if len(sys.argv)==1 else [tuple(map(int,sys.argv[1:3]))]):
        print(json.dumps(tally(q,T),separators=(',',':')))
