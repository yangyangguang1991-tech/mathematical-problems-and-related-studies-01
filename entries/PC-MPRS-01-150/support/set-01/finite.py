"""Rational expected range at infinity for finitely many centered starts."""
import argparse,itertools,json
from fractions import Fraction as F

def canonical(rows,m,sign):
    # Each row is (count, value at the anchor remainder).
    rows=sorted(set(rows),reverse=(sign==1))
    keep=[]
    for s,y in rows:
        for t,z in keep:
            p=m**abs(t-s)
            diff=z-p*y if t>=s else y-p*z
            if abs(diff)<p: break
        else: keep.append((s,y))
    if len(keep)==1:return ()
    keep.sort()
    t,z=keep[0]
    ans=tuple((s-t,y-m**(s-t)*z) for s,y in keep)
    for (si,yi),(sj,yj) in itertools.combinations(ans,2):
        p=m**(sj-si)
        assert abs(yj-p*yi)>=p
    return ans

def children(q,a,sign):
    m=a+1
    l=2*a+1
    extreme=max if sign==1 else min
    old=extreme(s for s,d in q)
    for j in range(l):
        rows=[]
        for s,d in q:
            y=m**s*j+d
            if y%l:rows.append((s+1,(m*y+a)//l))
            else:rows.append((s,y//l))
        change=extreme(s for s,y in rows)-old
        yield canonical(rows,m,sign),sign*(l*change-(l-1))

def dimensions(a,B):
    l,m=2*a+1,a+1
    h=k=0
    while m**(h+1)<=B:h+=1
    while m**k *B>=l**k:k+=1
    return h,k,k+3*(h+1)+1

def endgame(q,a):
    if not q:return F()
    assert len(q)==2
    s,d=q[1]
    e=abs(d)-(a+1)**s
    assert e in (0,1)
    if e==0:return F(1,(a+2)*(2*a+1)**s)
    if s==1 and a>=2:return F(1,2*a*(a+2))
    return F() if s else F(3,2*(a+2))

def endtest(a,B,initial,ans,transitions,queue):
    h,k,n0=dimensions(a,B)
    l=2*a+1
    law={initial:1}
    edges=dict(zip(queue,transitions))
    residual=[]
    for n in range(n0+h+6):
        if n>=k:
            for q in law:
                for (s,x),(t,y) in itertools.combinations(q,2):
                    p=(a+1)**(t-s)
                    assert abs(y-p*x)-p in (0,1)
        if n>=n0:
            assert all(endgame(q,a)==ans[q] for q in law)
            assert all(not q or q[1][0]==0 or abs(q[1][1])==(a+1)**q[1][0]+1 for q in law)
        if n>=n0:
            residual.append(sum(w*ans[q] for q,w in law.items()))
        nxt={}
        for q,w in law.items():
            for to,_ in edges[q]:
                if to:nxt[to]=nxt.get(to,0)+w
        law=nxt
    for x,y,z in zip(residual,residual[1:],residual[2:]):
        assert z-a*y+(a-1)*x==0
    assert ((l-1)*(a+2)*l**n0*ans[initial]).denominator==1

def pairtest():
    n=0
    for a in range(1,22):
        l,m=2*a+1,a+1
        for s in range(11):
            for e in (0,1):
                for sign_d in ((1,-1) if s else (1,)):
                    q=((0,0),(s,sign_d*(m**s+e)))
                    for sign in (1,-1):
                        edges=list(children(q,a,sign))
                        assert l*endgame(q,a)==sum((endgame(to,a)+F(g,l) for to,g in edges))
                        live=[(to[1][0],abs(to[1][1])-m**to[1][0]) for to,g in edges if to]
                        if s>0:
                            assert sorted(live)==([(s-1,0)] if e==0 else ([(0,0)] if s==1 and a>=2 else [])+[(s,1)])
                        else:
                            assert sorted(live)==([(0,0)]*(a-1) if not e else [(0,0)]*(2*a-2)+[(0,1)])
                        n+=l
    return n

def solve(a,starts,sign):
    initial=canonical([(0,u) for u in starts],a+1,sign)
    queue=[initial]
    pos={initial:0}
    transitions=[]
    diam=max(starts)-min(starts)
    l=2*a+1
    for q in queue:
        assert q
        for (s,x),(t,y) in itertools.combinations(q,2):
            assert abs(y-(a+1)**(t-s)*x)<=diam
        row=list(children(q,a,sign))
        transitions.append(row)
        for nxt,g in row:
            if nxt and nxt not in pos:
                pos[nxt]=len(queue)
                queue.append(nxt)
    # Independent topological recursion. Ignore self loops for the ordering.
    def potential(q):
        return sum(abs(y-(a+1)**(t-s)*x) for (s,x),(t,y) in itertools.combinations(q,2))
    dag={():F(0)}
    for q in sorted(queue,key=potential):
        edges=transitions[pos[q]]
        loops=sum(to==q for to,_ in edges)
        assert loops<=max(1,a-1)
        assert all(to==q or potential(to)<potential(q) for to,_ in edges)
        dag[q]=(sum(dag[to] for to,_ in edges if to!=q)+F(sum(g for _,g in edges),l))/(l-loops)
    # Sparse elimination over Q. The RHS sums rewards scaled by l.
    mat=[]
    for i,row in enumerate(transitions):
        r={i:F(l)}
        b=sum(g for _,g in row)
        assert b>=0 and b%l==0
        for nxt,g in row:
            if nxt:
                k=pos[nxt]
                r[k]=r.get(k,F(0))-1
        mat.append((r,F(b,l)))
    n=len(mat)
    for i,(r,b) in enumerate(mat):
        assert r[i]>0
        for j in range(i+1,n):
            t,u=mat[j]
            if i not in t:continue
            c=t.pop(i)/r[i]
            for k,g in r.items():
                if k!=i:t[k]=t.get(k,F(0))-c*g
            mat[j]=(t,u-c*b)
    ans={():F(0)}
    for i in reversed(range(n)):
        r,b=mat[i]
        ans[queue[i]]=(b-sum(g*ans[queue[k]] for k,g in r.items() if k!=i))/r[i]
    for q,row in zip(queue,transitions):
        assert ans[q]>=0
        assert l*ans[q]==sum(ans[nxt]+F(g,l) for nxt,g in row)
    assert dag==ans
    endtest(a,diam,initial,ans,transitions,queue)
    return ans,ans[initial]

def evaluate(a,starts,depth):
    starts=sorted(set(starts))
    assert a>=1 and len(starts)>=2 and depth>=0
    l=2*a+1
    d,u=solve(a,starts,1)
    e,v=solve(a,starts,-1)
    # Exhaustive replay. No pruning until the selected depth.
    if depth:
        sa=sb=F(0)
        for x in range(l**depth):
            rows=[]
            for i in starts:
                y=x+i
                k=0
                for _ in range(depth):
                    if y%l==0:y//=l
                    else:
                        k+=1
                        r=(-(a+1)*y+a)%l-a
                        y=((a+1)*y+r)//l
                rows.append((k,y))
            sa+=max(k for k,y in rows)+d[canonical(rows,a+1,1)]
            sb+=-min(k for k,y in rows)+e[canonical(rows,a+1,-1)]
        assert sa/l**depth-F(depth*(l-1),l)==u
        assert sb/l**depth+F(depth*(l-1),l)==v
    if len(starts)==3:
        assert 2*(u+v)==sum(evaluate(a,ij,0)[0] for ij in itertools.combinations(starts,2))
    if len(starts)==2 and starts[1]-starts[0]==1:assert u+v==F(2,a+2)
    return u+v,dict(a=a,starts=starts,states=[len(d)-1,len(e)-1],upper=str(u),
                    lower=str(v),Lambda=str(u+v),pi_kappa_squared=str((u+v)**2*l*l/(l-1)),
                    prefixes=(l**depth if depth else 0))

def test():
    cases=[]
    for a in (1,2,3,4):
        for S in ([0,2*a+2],[0,1],[0,1,2],[0,2,7],[-3,-1,0,4],[-7,-2,-1,3,8],list(range(4)),list(range(6)),list(range(10)),list(range(16))):
            x,r=evaluate(a,S,3)
            assert x==evaluate(a,[i+41 for i in S],0)[0]
            assert x==evaluate(a,[-i for i in S],0)[0]
            cases.append(r)
    return dict(pair_steps=pairtest(),tests=len(cases),prefixes=sum(r['prefixes'] for r in cases),cases=cases)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--a',type=int,default=1)
    p.add_argument('--starts',type=int,nargs='+',default=[0,1,2,3])
    p.add_argument('--depth',type=int,default=3)
    p.add_argument('--self-test',action='store_true')
    args=p.parse_args()
    out=test() if args.self_test else evaluate(args.a,args.starts,args.depth)[1]
    print(json.dumps(out,indent=1))
