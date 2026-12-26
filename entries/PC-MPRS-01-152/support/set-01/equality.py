"""Auxiliary elimination tests at z = 2m + 1. See SUPPORT.md for the scope of this computation."""
import json
from math import isqrt
from collections import Counter

def test(ok):
    if not ok:
        raise ArithmeticError("check failed")

def powers(limit):
    a = 1
    while a <= limit:
        yield a
        a *= 2

def power(n):
    return n > 0 and not n & (n-1)

def divisors(t):
    # Deterministic trial division and product expansion.
    ans=[1]
    d=3
    while d*d<=t:
        if not t%d:
            part=ans.copy()
            while not t%d:
                part=[x*d for x in part]
                ans+=part
                t//=d
        d+=2
    if t>1:
        ans+=[x*t for x in ans]
    return sorted(ans)

def small():
    count=Counter()
    rows=[]
    def visit(a,b,R,path,active):
        key=(a,b,R)
        test(key not in active)
        count["states"]+=1
        path=[(a,b)]+path
        count["max_depth"]=max(len(path),count["max_depth"])
        k=len(path)
        if R==1 and k>=3:
            test(min(a,b)==0)
            n=k+z
            D=1<<n
            coeff=0
            for i,(x,y) in enumerate(path):
                coeff=coeff*q+(1<<(i+x))
            X=(-pow(q,-k,D)*coeff)%D
            u=X or D
            w=u+1
            A,B=[],[]
            for i in range(n):
                test(u!=w)
                if u%2:
                    u=q*u+1
                    A.append(i)
                if w%2:
                    w=q*w+1
                    B.append(i)
                u//=2
                w//=2
            test(u==w and len(A)==len(B)==k)
            test(A==[i+x for i,(x,y) in enumerate(path)])
            test(B==[i+y for i,(x,y) in enumerate(path)])
            rows.append([q,m,k,z,n,X,u,A,B])
        for i in range(a+1):
            for h in range(b+1):
                t=(1<<i)-(1<<h)+2*R
                if not t%q:
                    visit(i,h,t//q,path,active|{key})
    for r in range(3,60):
        for q in divisors((1<<r)-1):
            m=q.bit_length()-1
            z=2*m+1
            if not (2<=m<30 and m+1<=r<=z):
                continue
            count['terminals']+=2
            for a,b in [(z,z-r),(z-r,z)]:
                visit(a,b,((1<<a)-(1<<b))//q,[],set())
    return dict(count),sorted(rows)

def roots(a,b,d):
    if not a:
        test(b or d)
        return {-d//b} if b and d%b==0 else set()
    disc=b*b-4*a*d
    if disc<0:
        return set()
    s=isqrt(disc)
    if s*s!=disc:
        return set()
    return {u//(2*a) for u in [-b+s,-b-s] if not u%(2*a)}

def polynomial(f):
    A,B,C=f(0),f(1),f(-1)
    test((B+C)%2==0)
    return roots((B+C)//2-A,(B-C)//2,A)

def short_last():
    # Large J. L in {1,2,4,8}. Necessary conditions only.
    cases=[]
    tests=0
    survivors=[]
    for L in powers(8):
        for d in range(1,4*L):
            if d<L*L:
                for S in powers(128):
                    # |q/M - 2sqrt(L/d)| < 1/1024,
                    # |(1-d/L^2)q/M - 1/S| < 1/1024.
                    # Use the relaxed sum of the errors 1/512.
                    u=4*L*(L*L-d)**2 * (512*S)**2
                    v=d*L**4
                    if (512-S)**2*v<=u<=(512+S)**2*v:
                        cases.append([L,d,S])
            for N in powers(512):
                if N<L:
                    continue
                for P in powers(1<<20):
                    # for P>2L the valuation forces Y=1 or 2
                    for Y in powers(P if P<=2*L else 2):
                        for Yp in powers(Y):
                            if (L*L-N)*P+N*L*(Y-L*Yp+2*d):
                                continue
                            tests+=1
                            if any((P*g+d)%(2*L*Y)==L*Y and ((2*L*P*g+P-L*Y)*g+d) %512==0 for g in range(1,512,2)):
                                survivors.append([L,d,N,P,Y,Yp])
    return cases,tests,survivors

def large_J_over_B():
    roots_found=[]
    for T in powers(16):
        for Y in powers(16*T if T==1 else 1):
            # G=(24TB+15-T+Y)/(26T), q=8TB+2TG+5
            H=26*T
            def f(B):
                g=24*T*B+15-T+Y
                Q=(8*T*B+5)*H+2*T*g
                return Q*g+(1-8*T*B*B)*H*H
            for B in sorted(polynomial(f)):
                roots_found.append([T,Y,B])
    return roots_found

def three():
    count=Counter()
    roots_found=[]
    survivors=[]
    for P in powers(64):
        for Y in powers(P):
            for e in range(1,147,2):
                K=4*P*e**3-2*Y*e*e+e-1
                test(K>0)
                for C in powers(2*K):
                    l=4*C-e
                    if C<2 or 2*K%C or l<=0:
                        continue
                    H=2*P*C*C-2*l
                    test(H!=0)
                    count['polynomials']+=1
                    def poly(B):
                        # Double both numerators to avoid division by 2.
                        S2=P*B*C+14*C-4*e
                        g=l*S2+2*C*C*Y-2*C
                        Q=2*P*C*S2+4*C*Y-4
                        return Q*g+(4-2*P*B*B)*H*H,Q,g
                    for B in sorted(polynomial(lambda x:poly(x)[0])):
                        t,Q,g=poly(B)
                        test(t==0)
                        count['integral_roots']+=1
                        roots_found.append([P,C,Y,e,B])
                        if power(B) and B>=C and Q%(2*H)==0 and g%(2*H)==0:
                            count['integral_pair']+=1
                            q,G=Q//(2*H),g//(2*H)
                            test(q*G+1==P*B*B//2)
                            if P*B>=1<<31 and q>0 and G>0:
                                survivors.append([P,C,Y,e,B,q,G])
    test(not survivors)
    return dict(count),roots_found

def many():
    count=Counter()
    roots_found=[]
    for P in powers(39):
        for W in powers(39//P):
            for e in range(1,40//(P*W)+1,2):
                if e*P*W>=40:
                    continue
                for lp in range(1,20*W,2):
                    if P*lp>=20*W:
                        continue
                    for C in powers(e+lp):
                        l=4*C-e
                        if C<2 or (e+lp)%C or l<=0:
                            continue
                        for Y in powers(P):
                            for Yp in powers(Y):
                                count['systems']+=1
                                D=2*(P*C*lp-W*l)
                                A,F=1-C*Y,2*W*l+1-C*W*Yp
                                if D==0:
                                    test(P*C==W and l==lp and A!=F)
                                    count['singular']+=1
                                    continue
                                Q,g=2*(P*C*F-W*A),l*F-lp*A
                                if Q%D or g%D:
                                    continue
                                count['integral_pair']+=1
                                q,G=Q//D,g//D
                                if q<=0 or G<=0:
                                    continue
                                B=isqrt(2*(q*G+1)//P)
                                if P*B*B!=2*(q*G+1) or not power(B):
                                    continue
                                count['positive_power']+=1
                                test(P*B<1<<31)
                                roots_found.append([P,C,Y,e,B,q,G,W,Yp,lp])
    return dict(count),roots_found

if __name__=='__main__':
    result={'small':small(),'large':short_last(),'divisible':large_J_over_B(),'three':three(),'many':many()}
    print(json.dumps(result,ensure_ascii=False,indent=2))
