"""Distinct-positive-root certificate for the two order-four families.
Use Python 3.11+. No packages. Floating point only proposes separators.
The pairwise separation signs are proved by integer interval arithmetic.
"""
from math import comb
import sys
if not __debug__: raise RuntimeError('Do not use -O.')

def p31(c,d,n):
    # original determinant divided by x^n, y = 1/x.
    return ((0,c*d*(d-c)),(n-d,c*n*(n-c)),(n-c,-d*n*(n-d)),(n,-(d-c)*(n-c)*(n-d)))
def p22(a,b,c):
    t=a+b+c;p=a*c;m=(a+b)*(b+c);r=b*t
    return ((0,p),(b,-m),(b+c,r),(a+b,-r),(t,m),(t+b,-p))
def rough(poly):
    lo,hi=0.,1.
    if len(poly)==4:
        (_,a),(i,b),(j,c),(k,d)=poly
        for _ in range(38):
            x=(lo+hi)*.5
            if a+b*x**i+c*x**j+d*x**k>0:lo=x
            else:hi=x
    else:
        (_,a),(i,b),(j,c),(k,d),(l,e),(t,f)=poly
        for _ in range(38):
            x=(lo+hi)*.5
            if a+b*x**i+c*x**j+d*x**k+e*x**l+f*x**t>0:lo=x
            else:hi=x
    return (lo+hi)*.5
def certsign(poly,x,bits):
    # approximate 2**bits * (x/2**bits)**k from below by squaring
    # and truncating at each multiplication. Error < k units for k>=1.
    S=1<<bits
    assert 0<x<S
    ps=[x]
    for _ in range(poly[-1][0].bit_length()-1):
        ps.append((ps[-1]*ps[-1])>>bits)
    val=poly[0][1]*S;error=0
    for k,c in poly[1:]:
        assert 0<k<=poly[-1][0]
        t=k;u=S
        while t:
            bit=t&-t
            u=(u*ps[bit.bit_length()-1])>>bits
            t-=bit
        val+=c*u
        error+=abs(c)*k
    if val>error:return 1
    if val< -error:return -1
    # exact fallback, including equality
    n=poly[-1][0]
    a=sum((c*pow(x,k))<<(bits*(n-k)) for k,c in poly)
    return (a>0)-(a<0)
def grid(poly,bits=88):
    lo,hi=0,1<<bits
    while hi-lo>1:
        x=(lo+hi)//2
        s=certsign(poly,x,bits)
        if s==0:return x,x
        if s>0:lo=x
        else:hi=x
    return lo,hi
def solve(row):
    if len(row)<2:return 0,0
    ordered=sorted((rough(poly),poly) for poly in row)
    last=0
    for i in range(1,len(ordered)):
        a,pa=ordered[i-1];b,pb=ordered[i]
        x=int((a+b)*(1<<51))
        if not(last<x<2**52 and certsign(pa,x,52)==-1 and certsign(pb,x,52)==1):
            cuts=sorted(grid(poly) for poly in row)
            for j in range(1,len(cuts)):
                if not cuts[j-1][1]<cuts[j][0]:
                    raise ArithmeticError(('Overlap in exact brackets',j,row))
            return len(cuts)-1,1
        last=x
    return len(row)-1,0
def run(N=320):
    print('Maximum integer diameter',N,flush=True)
    for kind in ['3+1','2+2']:
        total=0;seps=0;groups=0;retries=0;covered=0
        if kind=='3+1':
            def lists():
                for c in range(1,N,2):
                    for d in range(c+2,N-c-3,2):
                        yield [p31(c,d,n)for n in range(c+d+2,N+1,2)]
        else:
            def lists():
                for b in range(2,N,2):
                    for c in range(b+2,N-b-1,2):
                        yield [p22(a,b,c)for a in range(1,N-b-c,2)]+[p22(a,c,b)for a in range(1,N-b-c,2)]
        for row in lists():
            if len(row)<2:continue
            s,r=solve(row)
            total+=len(row);seps+=s;groups+=1;retries+=r
            if kind=='3+1':covered+=comb(len(row),2)
            else:
                # a and d odd. Number of pairs with a+d <= N-b-c.
                m=len(row)//2
                covered+=m*(m+1)//2
        print(kind,'groups',groups,'polynomials',total,'separators',seps,'fallback groups',retries,'candidate shapes',covered,flush=True)
        assert total==seps+groups
        h=N//2
        # Independent count. 3+1 c=2i+1,d=2j+1,j>i,n>=c+d+2.
        if kind=='3+1':
            assert covered==sum(comb(max(0,h-i-j-1),2) for i in range(h)for j in range(i+1,h))
        else:
            assert covered==sum(comb(max(0,h-i-j+1),2) for i in range(1,h)for j in range(i+1,h))
    print('All separators certified by integer arithmetic.')
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 320)
