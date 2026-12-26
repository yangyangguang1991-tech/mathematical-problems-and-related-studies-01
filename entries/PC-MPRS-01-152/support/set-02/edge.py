"""Auxiliary elimination tests at z = 2m. See SUPPORT.md for the scope of this computation."""
from math import isqrt
from collections import Counter
from itertools import product
import json

def powers(n):
    a = 1
    while a <= n:
        yield a
        a *= 2

def power(x):
    return x > 0 and (x & (x-1)) == 0

def check(x):
    if not x:
        raise ArithmeticError("proof check failed")

def roots(a, b, d):
    if not a:
        check(b or d)
        return {-d//b} if b and d%b == 0 else set()
    disc = b*b-4*a*d
    if disc < 0:
        return set()
    s = isqrt(disc)
    if s*s != disc:
        return set()
    return {u//(2*a) for u in (-b+s, -b-s) if u%(2*a) == 0}

def feasible(P, C, Y, e, B, q, G, W=1, Yp=None, lp=None):
    M, J = P*B, B//C
    if not (power(B) and B%C == 0 and M>=4 and M+3<=q<2*M and q%2 and
            1<=G<B and q*G==P*B*B-1 and J<=M//4 and 2*J>=P):
        return False
    l = 2*C-e
    check(q*l == 2*P*C*G+1-C*Y)
    R, rem = divmod(G+l,C)
    if rem or R% (2*Y) != Y:
        return False
    if lp is None:
        check(2*R == q-M+1)
        return True
    check(q*lp == 2*W*(G+l)+1-C*W*Yp)
    if J < P*W or q-M >= 2*(J//W):
        return False
    Rp, rem = divmod(G+lp,C*W)
    return not rem and Rp%(2*Yp) == Yp

def three():
    count, kept = Counter(), []
    for P in powers(8):
        for Y, e in product(powers(P),range(1,14,2)):
            K = 4*P*e**3-2*Y*e**2+e-1
            check(K>0)
            for C in powers(K):
                l = 2*C-e
                if C<2 or K%C or l<=0:
                    continue
                count['polynomials'] += 1
                H = 2*P*C*C-2*l
                check(H>0)
                def num(B):
                    S = P*B*C+3*C-2*e
                    g = l*S + C*C*Y - C
                    Q = 2*P*C*S+2*C*Y-2
                    return Q*g + (1-P*B*B)*H*H, Q, g
                d, f, h = (num(x)[0] for x in (0,1,-1))
                check((f-h)%2==0)
                a, b = (f+h)//2-d, (f-h)//2
                for B in sorted(roots(a,b,d)):
                    count['integer_roots'] += 1
                    t, Q, g = num(B)
                    check(t == 0)
                    if power(B) and B>=C:
                        count['power_roots'] += 1
                        if Q%H or g%H:
                            continue
                        q,G=Q//H,g//H
                        count['integral_qG'] += 1
                        if feasible(P,C,Y,e,B,q,G):
                            kept.append((P,C,Y,e,B,q,G))
    return {'counts':dict(count),'survivors':kept}

def many():
    count, kept = Counter(), []
    for P in powers(8):
        for W in powers(8//P):
            for e in range(1, 9, 2):
                if e*P*W>=9:
                    continue
                for lp in range(1,6*W,2):
                    if P*lp>=6*W:
                        continue
                    for C in powers(e+lp):
                        l = 2*C-e
                        if C<2 or (e+lp)%C or l<=0:
                            continue
                        for Y in powers(P):
                            for Yp in powers(Y):
                                count['systems'] += 1
                                D = 2*(P*C*lp-W*l)
                                A, F = 1-C*Y, 2*W*l+1-C*W*Yp
                                if D==0:
                                    check(P*C==W and l==lp and A!=F)
                                    count['singular'] += 1
                                    continue
                                Q, g = 2*(P*C*F-W*A), l*F-lp*A
                                if Q%D or g%D:
                                    continue
                                q, G = Q//D, g//D
                                count['integral_qG'] += 1
                                if q*G<=0:
                                    continue
                                B = isqrt((q*G+1)//P)
                                if P*B*B != q*G+1 or not power(B):
                                    continue
                                count['power_roots'] += 1
                                if feasible(P,C,Y,e,B,q,G,W,Yp,lp):
                                    kept.append((P,C,Y,e,B,q,G,W,Yp,lp))
    return {'counts':dict(count),'survivors':kept}

def solve():
    result = {'k=3':three(),'k>=4':many()}
    print(json.dumps(result, indent=2))
    check(all(not d['survivors'] for d in result.values()))
if __name__=='__main__':
    solve()
