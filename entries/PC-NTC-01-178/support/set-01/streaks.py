"""Exact table by Ruget's white and black identities. Independent of synchronization."""
from collections import deque
import json,sys

def table(N):
    assert N>=5
    a=bytearray(N+1)
    a[1:5]=bytes((0,1,2,5))
    for n in range(5,N+1):
        if n%3!=1:
            a[n]=1+a[2*n//3]
        else:
            b=(4*n+2)//3
            u,t=divmod(b,3)
            if t==1:
                a[n]=3+a[2*u]
            elif t==2:
                a[n]=3+a[2*u+1]
            else:
                a[n]=3+min(a[2*u-1],a[2*u])
    return a

def bfs(N):
    q=deque([1])
    vals={1:0}
    left=N-1
    while left:
        x=q.popleft()
        for v in ((3*x+1)//2,x//2):
            if v>0 and v not in vals:
                vals[v]=vals[x]+1
                if v<=N:left-=1
                q.append(v)
    return [vals[n] for n in range(1,N+1)]

def main(N):
    a=table(N)
    K=min(N,1000)
    assert list(a[1:K+1])==bfs(K)
    records=[]
    best=0
    start=1
    cuts=0
    summary={}
    for n in range(2,N+2):
        if n<=N and a[n]==a[start]:continue
        length=n-start
        if length>best:
            best=length
            records.append([length,start,a[start]])
        cuts+=1
        start=n
    for length,pos,h in [(14,170,17),(69,4711,36),(106,20303,45),(305,165057,61),(735,940908,68)]:
        if N>=pos+length:assert [length,pos,h] in records
    assert len(a)==N+1
    return dict(top=N,bfs_prefix=K,changes=cuts-1,maximum_height=max(a),columns=['length','first','height'],records=records)
if __name__=='__main__':print(json.dumps(main(int(sys.argv[1]) if len(sys.argv)>1 else 10000000),indent=1))
