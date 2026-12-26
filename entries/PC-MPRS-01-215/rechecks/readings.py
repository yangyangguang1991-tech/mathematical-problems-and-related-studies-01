"""Integer and polynomial tests for the two readings of EO_u."""
from fractions import Fraction
from math import gcd
from coefficients import series


def literal(N):
    # Track multiplicities directly, in increasing order of the parts.
    # Entries with an odd part cannot acquire any even part later.
    even, both = [1]+[0]*N, [0]*(N+1)
    for j in range(1,N+1):
        if j%2:
            for i in range(j,N+1):
                both[i] += even[i-j]+both[i-j]
        else:
            for i in range(N,j-1,-1):
                even[i] += even[i-j]
    return [x+y for x,y in zip(even,both)]


def counts():
    D = literal(304)
    a = series(12,9000)
    assert all(D[2*i]==a[i] for i in range(6))
    assert [D[i] for i in (12,42,22,20,154,304)] == [21,1768,118,87,28057353,148887078035]
    assert [a[i//2] for i in (12,42,22,20)] == [22,2048,128,93]
    assert [D[i]%64 for i in (22,36,64,50,78,92)] == [54,11,11,34,42,52]
    print("D and U for weights 12, 42, 22, 20",[(D[i],a[i//2]) for i in (12,42,22,20)])
    b = [1]+[0]*500
    for j in range(1,len(b)):
        for _ in range(14):
            for i in range(len(b)-1,j-1,-1):
                b[i] += b[i-j]
    for n,y in enumerate(b):
        assert 7*a[7*n+4]==64*y-(a[n//7] if n%7==0 else 0)
    print("Seven-dissection coefficients",len(b))
    g = [i//2%2 for i in a[1::2]]
    num = 0
    for P in range(1,65):
        if gcd(6,P)!=1 or any(P%(i*i)==0 for i in range(2,P+1)):
            continue
        if any(P%i==0 and i%24==13 for i in range(2,P+1)):
            continue  # Below 65, both 13 and 37 and also 61 are prime.
        m,r=divmod(13*(P*P-1)//24,P)
        for n in range((len(g)-1-r)//P+1):
            assert g[P*n+r]==(g[(n-m)//P] if n%P==m else 0)
            num += 1
    print("Dilation tests", num)


def reductions():
    # First identity has degree at most 18 after clearing u.
    for t in range(2,35):
        u=1-t
        v=Fraction(t*t,4*u)
        S=1+7*v+8*v*v
        P,R=1+t**8-u**8,t**8
        assert 256*u**8*v*(S**3-3*v*v*S)==P*P-2*R-R*P
    # The last two have weighted degree at most 17 for weights 1,2
    # on v,x. Division by x^2-Sx+v^2 never increases this bound.
    for v in range(33):
        S=1+7*v+8*v*v
        h=3*v*(7+16*v)
        class Pair:
            def __init__(self,a,b=0):
                self.a,self.b=(a.a,a.b) if isinstance(a,Pair) else (a,b)
            def __add__(self,o):
                q=Pair(o)
                return Pair(self.a+q.a,self.b+q.b)
            __radd__=__add__
            def __neg__(self):
                return Pair(-self.a,-self.b)
            def __sub__(self,o):
                return self+(-o)
            def __rsub__(self,o):
                return (-self)+o
            def __mul__(self,o):
                q=Pair(o)
                z=self.b*q.b
                return Pair(self.a*q.a-v*v*z,self.a*q.b+self.b*q.a+S*z)
            __rmul__=__mul__
            def __pow__(self,n):
                z=Pair(1)
                for _ in range(n):
                    z=z*self
                return z
        x=Pair(0,1)
        y=S-x
        diff=(x-1)**2*x*(1+64*v*y**3)*(x-7*y+h)**2-(1-y)**2*y*(1+64*v*x**3)*(7*x-y-h)**2
        assert diff.a==diff.b==0
        A=9-48*y-176*y**2-128*y**3
        R=-16+128*y
        diff=7*y*(64*x**2-1)*(1-y)**2-x*(x-1)**2*A-7*x**2*y*(1-y)*(x-1)*R
        assert diff.a==diff.b==0
    print("Three polynomial identities verified by interpolation at 33 nodes")


if __name__ == "__main__":
    counts()
    reductions()
