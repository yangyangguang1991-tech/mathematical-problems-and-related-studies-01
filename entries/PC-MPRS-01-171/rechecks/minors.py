"""Check the finite Lucas coefficient, sign, shift and cost computations."""
from itertools import combinations, product, accumulate
from math import comb,prod
from fractions import Fraction as F

def mul(f,g):
    return [sum(f[j]*g[i-j] for j in range(i+1)) for i in range(len(f))]

def power(f,n):
    if n==0:return [1]+[0]*(len(f)-1)
    g=power(f,n//2)
    h=mul(g,g)
    return h if n%2==0 else mul(h,f)

def determinant(a):
    a=[r[:] for r in a]
    prev=sign=1
    for k in range(len(a)-1):
        if not a[k][k]:
            j=next((j for j in range(k+1,len(a)) if a[j][k]),None)
            if j is None:return 0
            a[k],a[j]=a[j],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                q,r=divmod(pivot*a[i][j]-a[i][k]*a[k][j],prev)
                assert r==0
                a[i][j]=q
        prev=pivot
    return sign*a[-1][-1]

def minors(n,L,delta):
    size=2*L+10
    u=[(-1)**i*(comb(2*i,i)//(i+1)) for i in range(size)]
    v=[1]+u[:-1]
    assert mul(v,u)==[1]+[0]*(size-1)
    vn=power(v,n)
    assert vn==[n*comb(n-i,i)//(n-i) for i in range(size)]
    un=power(u,n)
    assert un==[(-1)**i*n*comb(n+2*i,i)//(n+2*i) for i in range(size)]
    p=[1,4]+[0]*(size-2)
    f=mul(un,power(p,delta+1))
    g=mul(vn,power(p,delta))
    c=vn if delta else mul(vn,[(-4)**i for i in range(size)])
    jobs=0
    for length in range(L+1):
        for selected in combinations(range(1+delta,L+delta+1),length):
            l=length+1
            a=[[g[i+k] for k in reversed(selected)]+[c[i+delta]] for i in range(l+1)]
            for t in range(l+1):
                rows=[i for i in range(l+1) if i!=t]
                actual=determinant([a[i] for i in rows])
                assert actual>0
                if not delta:
                    M=[]
                    for w in range(l+1):
                        M.append(determinant([a[i][:-1]+[vn[i-w] if i>=w else 0] for i in rows]))
                    assert actual==sum((-4)**i*v for i,v in enumerate(M))
                    assert all(x>=0 for x in M)
                    assert all(4*y*(n//2)<=32*l*(l+L)*x for x,y in zip(M,M[1:]))
                jobs+=1
            for start in [2+delta,3+delta]:
                full=determinant([[f[start+i]]+row for i,row in enumerate(a)])
                assert full*(-1)**start>0
    return jobs

def shift(d,v,weights):
    pts=sorted(((-u)%d,j) for j,u in enumerate(v))
    gaps=[(p-pts[i-1][0]+(d if not i else 0),j) for i,(p,j) in enumerate(pts)]
    sums=list(accumulate((g-weights[j] for g,j in gaps),initial=0))
    cut=sums.index(min(sums))
    r=pts[cut-1][0]
    t=need=0
    for gap,j in gaps[cut:]+gaps[:cut]:
        t+=gap
        need+=weights[j]
        assert d-(r+v[j])%d==t and t>=need
    return len(set(v))<len(v)

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    for n,L,delta in [(512,6,1),(513,6,1),(81000,6,0),(81001,6,0)]:
        print("Minors",n,L,delta,minors(n,L,delta))
    total=ties=0
    for d in (2,4,6,8):
        for k in range(2,min(4,d)+1):
            for weights in product(range(1,d-k+2),repeat=k):
                if sum(weights)>d:continue
                for v in product(range(d),repeat=k):
                    ties+=shift(d,v,weights)
                    total+=1
    print("Circle configurations",total,"with ties",ties)
    assert (36*380000)**2<2*10**14
    assert 24*4*10**14<10**17 and F(32,10000)/(1-F(1,10**21))<F(1,4)
    for C in range(1001):
        L=1+(C+1)//2
        for R in {0,1,L}:
            K=R+2+max(3,L)
            assert K+1<=C+7 and C+22<=6*K
            assert (R+1)*(R+1+L)<=2*(R+3)*(L+3)
    print("Integer and rational endpoints passed")

if __name__=="__main__":main()
