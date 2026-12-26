"""Exact certificates for last digits of cube powers. Python 3.11+."""
from fractions import Fraction as F

def word(e,n):
    a=[0]
    for i in range(1,n+1):
        a.append(pow(i,e,10) if i%10 else a[i//10])
    return a

def leading_ranks(a,n,p):
    # Pivot positions for the first n rows, without interchanging columns.
    piv={}
    ok={0}
    for i in range(n):
        row=a[i:i+n]
        for j in range(n):
            if row[j]%p==0:
                continue
            if j not in piv:
                t=pow(row[j],-1,p)
                piv[j]=[t*u%p for u in row[j:]]
                break
            t=row[j]
            row[j:]=[(x-t*y)%p for x,y in zip(row[j:],piv[j])]
        if len(piv)==i+1 and max(piv)==i:
            ok.add(i+1)
    return ok

def det(a):
    n=len(a)
    a=[row[:] for row in a]
    sign=1
    prev=1
    for i in range(n-1):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None:
            return 0
        if k!=i:
            a[i],a[k]=a[k],a[i]
            sign=-sign
        pivot=a[i][i]
        for k in range(i+1,n):
            for j in range(i+1,n):
                v=a[k][j]*pivot-a[i][j]*a[k][i]
                a[k][j],rem=divmod(v,prev)
                assert rem==0
        prev=pivot
    return sign*a[-1][-1] if n else 1

def cubic():
    a=word(3,1000)
    b=[a[j+1]-a[j] for j in range(1000)]
    q=[3,-2,8,-2,3]
    r=[-10,47,-9,19,3]
    assert sum(r)==5*sum(q)==50
    for i in range(-4,6):
        t=sum(q[j]*b[i+j] for j in range(5) if i+j>=0)
        assert t==(r[-i] if i<=0 else -37 if i==5 else 0)
    def shift(z,i):return [0]*i+z+[0]*(3-i)
    assert det([shift(z,i) for z in [q,r] for i in range(4)])!=0
    c=[5]+a[1:10][::-1]
    assert sum(x*(-1)**j for j,x in enumerate(c))==0
    for d in [1,-1]:
        y=c[:]
        for k in range(9,3,-1):
            for h in range(1,5):
                y[k-h]-=y[k]*d**h
            y[k]=0
        assert any(y)
    s=[a[j+1]-a[j] for j in range(1,999)]
    assert all(10007%j for j in range(2,101))
    sizes=leading_ranks(s,480,10007)
    good=[d for d in range(52,481) if d-1 in sizes and d in sizes]
    assert [d for d in range(52,481) if d not in good]==[j+b for j in [150,250,350,450] for b in [-1,0,1]]
    intervals=[(F(22,23)*F(440,9),100-F(440,9))]
    intervals.extend((F(22*d,23),d) for d in good)
    intervals.append((F(22,23)*F(4400,9),1000-F(4400,9)))
    assert intervals[0][0]<48 and intervals[-1][1]>480
    assert all(x<z<y<w for (x,y),(z,w) in zip(intervals,intervals[1:]))
    assert all(F(2*d,d-1)<F(45,22) for d in good)
    print(len(good),'auxiliary intervals, strict cover of [48,480], cubic exponent',F(45,22))

if __name__=='__main__':
    cubic()
