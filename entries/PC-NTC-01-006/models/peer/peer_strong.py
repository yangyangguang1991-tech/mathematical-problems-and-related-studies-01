"""Check all projected records via residue-field covers and direct number-field images.

Only input exponent vectors, the first projection and its incidence signature are read.
For any true ordinate a good finite prime gives a compulsory residue factor of f.
The modular screen can only enlarge the candidate equality set. Exact point values
are reconstructed from a primitive rational generator on the residual components.
"""
from collections import Counter
from functools import cache, lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import argparse
import hashlib
import json
import time
from peer_tensor import HERE,MODELS,T,coeffcode,fmpq_mat,fmpq_poly,polys,trace_query
from flint import nmod_poly

ONE=fmpq_poly([1]); ZERO=fmpq_poly()
PRIMES=[p for p in range(103,1000) if all(p%d for d in range(2,int(p**.5)+1))]


def graph_counts(n,eq):
    def rank(edges):
        parent={}
        def root(a):
            while a in parent:
                a=parent[a]
            return a
        for a,b in edges:
            a=root(a); b=root(b)
            if a!=b:parent[a]=b
        return len(parent)
    sums=rank((((i,j),(k,l)) for i,j,k,l in eq))
    diff=rank((edge for i,j,k,l in eq for edge in (((i,k),(l,j)),((i,l),(k,j)),((k,i),(j,l)),((l,i),(j,k)))))
    return n*(n+1)//2-sums,n*(n-1)+1-diff


def trim(a):
    while a and not a[-1]:a.pop()
    return a


class NumberFiber:
    def __init__(self,h):
        self.h=fmpq_poly(list(h));self.xx=T%self.h
        self.xp=[ONE]
        self.memo={}

    def spec(self,terms):
        if terms not in self.memo:
            q=[ZERO]*(1+max(j for (i,j),c in terms))
            for (i,j),c in terms:
                while len(self.xp)<=i:self.xp.append(self.xp[-1]*self.xx%self.h)
                q[j]=q[j]+self.xp[i]*c
            self.memo[terms]=trim(q)
        return self.memo[terms]

    def normalize(self,q):
        if not q or q[-1]==1:return q
        d,v,w=q[-1].xgcd(self.h);assert d==1
        return [u*v%self.h for u in q]

    def division(self,a,b):
        assert b and b[-1]==1
        r=a[:];q=[ZERO]*max(0,len(r)-len(b)+1)
        while len(r)>=len(b):
            off=len(r)-len(b);c=r[-1];q[off]=c;r.pop()
            for j,d in enumerate(b[:-1]):
                if d:r[off+j]=r[off+j]-(c*d%self.h)
            trim(r)
        return q,r

    def gcd(self,a,b):
        while b:
            b=self.normalize(b);a,b=b,self.division(a,b)[1]
        return self.normalize(a)

    def squarefree(self,q):
        q=self.normalize(q)
        g=self.gcd(q,[j*q[j] for j in range(1,len(q))]);a,r=self.division(q,g);assert not r
        return a

    def fields(self,q):
        q=self.normalize(q);a=self.h.degree();b=len(q)-1
        if b==1:
            yield self.h,self.xx,-q[0]
            return
        N=a*b;X=fmpq_mat(N,N);Y=fmpq_mat(N,N)
        xp=ONE
        for i in range(a):
            for j in range(b):
                col=b*i+j
                u=(xp*self.xx)%self.h
                for ii,c in enumerate(u.coeffs()):X[b*ii+j,col]=c
                if j+1<b:Y[col+1,col]=1
                else:
                    for jj,d in enumerate(q[:-1]):
                        u=(-xp*d)%self.h
                        for ii,c in enumerate(u.coeffs()):Y[b*ii+jj,col]=c
            xp=xp*self.xx%self.h
        v0=fmpq_mat(N,1);v0[0,0]=1
        for c in range(1,N*(N-1)//2+2):
            op=X+c*Y;power=v0;basis=fmpq_mat(N,N)
            for j in range(N):
                for i in range(N):basis[i,j]=power[i,0]
                power=op*power
            if basis.rank()!=N:continue
            rhs=fmpq_mat(N,2)
            for i in range(N):rhs[i,0]=X[i,0];rhs[i,1]=power[i,0]
            sol=basis.solve(rhs);xx=fmpq_poly([sol[i,0] for i in range(N)]);yy=(T-xx)/c
            minimal=fmpq_poly([-sol[i,1] for i in range(N)]+[1]);assert minimal.gcd(minimal.derivative())==1
            for H,e in minimal.factor()[1]:
                assert e==1
                yield H,xx%H,yy%H
            return
        raise AssertionError('separating generator')


def evaluate(E,H,X,Y):
    xp=[ONE];yp=[ONE]
    for i in range(max(i for i,j in E)):xp.append(xp[-1]*X%H)
    for j in range(max(j for i,j in E)):yp.append(yp[-1]*Y%H)
    v=[xp[i]*yp[j]%H for i,j in E]
    return v,xp,yp


def main(src,dest):
    tic=time.monotonic();payload=src.read_bytes();source=json.loads(payload);group=source['group'];bound=source['bound']
    raw=(MODELS/('model216.json' if group==1 else f'model_group_{group}.json')).read_bytes();E=list(map(tuple,json.loads(raw)['exponents']));n=len(E)
    if source.get('transposed'):E=[(b,a) for a,b in E]
    ids,inc,vertical=polys(E)
    sig=hashlib.sha256(json.dumps([(h,inc[h]) for h in ids],separators=(',',':')).encode()).hexdigest();assert sig==source['component_signature']
    # Negative numbers denote vertical factors in fast graph keys.
    vert={h:-1-i for i,h in enumerate(vertical)}
    rel={i:set(inc[f]) for i,f in enumerate(ids)};rel.update({vert[h]:set(z) for h,z in vertical.items()})
    @lru_cache(maxsize=80000)
    def counts(keys):
        eq=set()
        for j in keys:eq.update(rel[j])
        return graph_counts(n,eq)
    def graph(base,extra):return counts(tuple(sorted(set(base)|set(extra))))
    def could(base,opts):
        s,d=graph(base,());s2,d2=graph(base,opts)
        if s-d2<=bound:return False
        if s-d>bound or s2-d2>bound or len(opts)>7:return True
        # Try both truth values of each optional component. Interval bounds are monotone.
        if not opts:return False
        g=opts[-1];rest=opts[:-1]
        return could(base,rest) or could(base+(g,),rest)
    @cache
    def residues(h):
        roots=[]
        for p in PRIMES:
            if not h[-1]%p:continue
            for r in range(2,p):
                y=0
                for a in reversed(h):y=(y*r+a)%p
                if y==0:
                    roots.append((p,r));break
            if len(roots)>=4:break
        return roots
    @lru_cache(maxsize=120000)
    def red(i,p,r):
        terms=ids[i];q=[0]*(1+max(j for (u,j),c in terms))
        for (a,b),c in terms:q[b]+=c*pow(r,a,p)
        return nmod_poly(q,p)
    @lru_cache(maxsize=30000)
    def redf(i,p,r):return tuple(u for u,e in red(i,p,r).factor()[1])
    maxy=[max(j for (u,j),c in s) for s in ids]
    def finite_screen(i,h,js,base):
        possible=set(js);used=0
        for p,r in residues(h):
            f=red(i,p,r)
            if f.degree()!=maxy[i]:continue
            used+=1;union=set();exists=False
            for v in redf(i,p,r):
                active=tuple(j for j in possible if not red(j,p,r)%v)
                if could(base,active):exists=True;union.update(active)
            if not exists:return None,used
            possible=union
            if used==2:break
        return sorted(possible),used
    cachefield=lru_cache(maxsize=200)(NumberFiber)
    stats=Counter();positive=[];imagehist=Counter();step=0
    for i,h0,js,smax,dmin in source['survivors']:
        step+=1;h=tuple(h0);base=(i,vert[h]) if h in vert else (i,)
        assert graph(base,())[0]==smax and graph(base,js)[1]==dmin
        if not could(base,tuple(js)):stats['excluded_boolean']+=1;continue
        js,used=finite_screen(i,h,js,base);stats['good_modular_reductions']+=used
        if js is None:stats['excluded_residue_fields']+=1;continue
        K=cachefield(h);f=K.squarefree(K.spec(ids[i]));stats['exact_fibres']+=1
        if len(f)<2:continue
        forced=graph(base,())
        if forced[0]-forced[1]>bound:pieces=[f]
        else:
            pieces=[];remaining=f
            for j in js:
                if len(remaining)<=1:break
                q=K.gcd(remaining,K.spec(ids[j]))
                if len(q)>1:
                    pieces.append(q);remaining,r=K.division(remaining,q);assert not r
        for q in pieces:
            stats['residual_algebras']+=1
            for H,X,Y in K.fields(q):
                stats['number_fields']+=1
                if not X or not Y:stats['off_torus']+=1;continue
                v,xp,yp=evaluate(E,H,X,Y)
                if len(set(map(coeffcode,v)))!=n:stats['collapsed']+=1;continue
                s=len({coeffcode(a+b) for a,b in combinations_with_replacement(v,2)})
                d=len({coeffcode(a-b) for a in v for b in v});imagehist[s-d]+=1
                if s-d<=bound:stats['directly_bounded']+=1;continue
                positive_count=(trace_query(H,ONE)+trace_query(H,X)+trace_query(H,Y)+trace_query(H,X*Y%H));assert positive_count>=0 and not positive_count%4
                if not positive_count:stats['not_positive']+=1;continue
                def vanished(f):
                    val=ZERO
                    for (a,b),c in f:val+=xp[a]*yp[b]*c
                    return not val%H
                if any(vanished(f0) for f0 in ids[:i]):stats['earlier_component']+=1;continue
                inv=[a.xgcd(H)[1]%H for a in v]
                products=len({coeffcode(a*b%H) for a,b in combinations_with_replacement(v,2)})
                quotients=len({coeffcode(a*b%H) for a in v for b in inv})
                positive.append(dict(first=i,h=list(h),field=coeffcode(H),X=coeffcode(X),Y=coeffcode(Y),sums=s,differences=d,products=products,quotients=quotients,positive_embeddings=positive_count//4))
        if step%1000==0:print('records',step,'elapsed',round(time.monotonic()-tic,1),'statistics',stats,'positive',len(positive),flush=True)
    out=dict(group=group,bound=bound,slices=[source['start'],source['stop'],source['nonvertical']],source_sha256=hashlib.sha256(payload).hexdigest(),model_sha256=hashlib.sha256(raw).hexdigest(),signature=sig,records=step,stats=stats,field_gap_histogram=imagehist,positive_above_bound=positive,seconds=round(time.monotonic()-tic,3))
    dest.write_text(json.dumps(out,indent=2)+'\n');print('FINISHED',out['seconds'],stats,'positive',len(positive),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('group',type=int,nargs='?',default=5);ap.add_argument('--source',type=Path);ap.add_argument('--output',type=Path);arg=ap.parse_args()
    main(arg.source or MODELS/f'strong_{arg.group}.json',arg.output or HERE/f'peer_strong_{arg.group}.json')
