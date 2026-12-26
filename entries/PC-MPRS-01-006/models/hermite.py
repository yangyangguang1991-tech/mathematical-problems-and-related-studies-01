"""Verify all real root counts via rational trace forms, independently of Sturm.

Only the Python standard library is used. An input row describes a reduced
finite algebra Q[X,Y]/(h(X), P(X,Y)), where P is monic over Q[X]/h.
"""
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import argparse, json


def power_sums_rational(h,limit):
    n=len(h)-1
    out=[Fraction(n)]
    for k in range(1,limit+1):
        a=sum(h[n-j]*out[k-j] for j in range(1,min(n,k-1)+1))
        if k<=n:
            a+=k*h[n-k]
        out.append(-a)
    return out


def matrix_signature(rational):
    # Symmetric congruence elimination. Positive common factors may be removed.
    denom=lcm(*(c.denominator for row in rational for c in row))
    a=[[int(c*denom) for c in row] for row in rational]
    result=0
    while a:
        n=len(a)
        i=next((k for k in range(n) if a[k][k]),None)
        if i is None:
            pair=next(((u,v) for u in range(n) for v in range(u) if a[u][v]),None)
            if pair is None:
                break
            i,j=pair
            diag=a[i][i]+2*a[i][j]+a[j][j]
            for k in range(n):
                if k!=i:
                    a[i][k]=a[k][i]=a[i][k]+a[j][k]
            a[i][i]=diag
        a[i],a[-1]=a[-1],a[i]
        for row in a:
            row[i],row[-1]=row[-1],row[i]
        p=a[-1][-1]
        sg=1 if p>0 else -1
        result+=sg
        size=n-1
        b=[[sg*(p*a[u][v]-a[u][-1]*a[-1][v]) for v in range(size)] for u in range(size)]
        scale=reduce(gcd,(abs(x) for row in b for x in row),0)
        a=[[x//scale for x in row] for row in b] if scale>1 else b
    return result


class Quotient:
    def __init__(self,h):
        self.h=tuple(Fraction(c,h[-1]) for c in h)
        self.n=len(h)-1
        self.zero=(Fraction(0),)*self.n
        self.one=(Fraction(1),)+self.zero[1:]

    def element(self,coeff):
        v=tuple(Fraction(x) for x in coeff)
        assert len(v)<=self.n
        return v+self.zero[len(v):]

    def multiply(self,a,b):
        n=self.n
        c=[Fraction(0)]*(2*n-1)
        for i,u in enumerate(a):
            if u:
                for j,v in enumerate(b):
                    if v:
                        c[i+j]+=u*v
        for i in range(len(c)-1,n-1,-1):
            if c[i]:
                for j in range(n):
                    c[i-n+j]-=c[i]*self.h[j]
        return tuple(c[:n])


def hermite_count(h,polynomial):
    K=Quotient(h)
    m,n=K.n,len(polynomial)-1
    f=[K.element(row) for row in polynomial]
    assert h[0] and f[0]!=K.zero and f[-1]==K.one
    xtrace=power_sums_rational(K.h,3*m-2)
    ytrace=[tuple(n*v for v in K.one)]
    for k in range(1,2*n):
        total=[Fraction(0)]*m
        for i in range(1,min(n,k-1)+1):
            prod=K.multiply(f[n-i],ytrace[k-i])
            for j,a in enumerate(prod):
                total[j]+=a
        if k<=n:
            for j,a in enumerate(f[n-k]):
                total[j]+=k*a
        ytrace.append(tuple(-a for a in total))
    trace={(a,b):sum(c*xtrace[a+i] for i,c in enumerate(ytrace[b]))
           for a in range(2*m) for b in range(2*n)}
    basis=[(i,j) for i in range(m) for j in range(n)]
    sig=[]
    for u,v in ((0,0),(1,0),(0,1),(1,1)):
        matrix=[[trace[i+k+u,j+l+v] for k,l in basis] for i,j in basis]
        sig.append(matrix_signature(matrix))
    assert sum(sig)%4==0
    return sum(sig)//4


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files',nargs='+',type=Path)
    args=parser.parse_args()
    for path in args.files:
        data=json.loads(path.read_bytes())
        rows=data['real_root_tests']
        for h,polynomial,expected in rows:
            assert hermite_count(h,polynomial)==expected,(h,polynomial,expected)
        print(path.name,'verified',len(rows),'rational trace form tests')
