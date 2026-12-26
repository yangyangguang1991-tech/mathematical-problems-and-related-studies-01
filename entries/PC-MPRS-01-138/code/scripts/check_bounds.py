"""Exact checks for entries 138, 139, 140, 223, 227 and 236, including the one-jump controls in 223."""
from fractions import Fraction as Q
from math import factorial as fact
from math import prod
import sys

if not __debug__:
    sys.exit('Run this script without Python optimization.')


def logbounds(x):
    y=(x-1)/(x+1)
    assert 0<y<1
    lo=sum(2*y**(2*j+1)/(2*j+1)for j in range(18))
    return lo,lo+2*y**37/(37*(1-y*y))
def certificate():
    L,U=logbounds(Q(2))
    H=sum(Q(1,k)for k in range(1,65))
    gl=H-6*U-Q(1,128);gu=H-6*L-Q(1,128)+Q(1,12*64**2)
    assert 0<gl<gu<1
    series=lambda y:sum(y**j/fact(j)for j in range(19))
    el=series(gl);eu=series(gu)+gu**19/(fact(19)*(1-gu/20))
    c,M,a,x0 = map(Q,'3.062145 .204724 .573626 1.131'.split())
    d=Q('3.562145');ell=c*(1-a)/a
    assert Q('1.78')<el<eu<d/2<Q(15,8)
    assert c==d-Q(1,2) and d>=c>3*M and 1-2*a+M*(1-1/d)<0
    assert 0<2*M<ell and all(v*(1-v/c)>=M for v in [2*M,ell])
    def poly(v):return (c+v)*M*((2*d+(d-3)*v)*(d+v)**2+2*d*d*v)-d*v*(c-v)*(d+v)**2
    a0=(1+M*(1-1/d))/2
    assert a>a0
    for i in range(5):
        v=Q(i)
        assert poly(v)==2*d*(c+v)*(d+v)**2*(M-v*(c/(c+v)-a0+M/d-M*d/(d+v)**2))
    w=[poly(x0+i)for i in range(5)];seq=[]
    while w:
        seq.append(w[0]);w=[j-i for i,j in zip(w,w[1:])]
    b,e,f,g,h=seq
    p=[b,e-f/2+g/3-h/4,f/2-g/2+11*h/24,g/6-h/4,h/24]
    assert p[0]>Q(1,10000) and abs(p[1])<Q(1,125) and p[2]-x0*p[3]>37
    assert p[3]>0 and p[4]>0 and Q(1,125)**2<4*37*Q(1,10000)
    assert all(poly(i)==sum(p[j]*(i-x0)**j for j in range(5))for i in range(5))
    print('Exact certificate: 1.78 < exp(gamma) < 1.7810725, quartic and endpoints pass for alpha=0.573626.')
    l54,u54=logbounds(Q(5,4));t=Q(8,15)
    assert (1+l54)/Q(9,4)>t and u54<Q(4,5)
    assert (1+L)/3>t and (Q(3,2)+L)/4>t
    assert (1+Q(1,8))/(2+Q(1,8))<=t and 1/(2-Q(1,8))<=t and t*eu<1
    for m in [4,5,8,16,64,512]:
        l=Q(1,m);lo,hi=2-l,Q(2)
        assert 2*logbounds(1+l)[0]>l
        for _ in range(48):
            v=(lo+hi)/2
            r,s=logbounds(v+l-1)
            if v*s<l:lo=v
            elif v*r>l:hi=v
            else:raise ArithmeticError('insufficient log precision')
        assert hi-lo==l/2**48 and 1/lo<t
    print('Buchstab bounds OK. Six sample optimal left endpoints enclosed by rational bisection, widths l/2^48.')


def systems(start, scale, remaining):
    """Increasing, disjoint open intervals with endpoints on a rational grid."""
    for left in range(start, scale):
        for right in range(left+1, scale+1):
            yield [(left,right)]
            if remaining>1:
                for rest in systems(right,scale,remaining-1):
                    yield [(left,right)]+rest


def admissible(pairs, scale):
    # Sum of left endpoints < scale. Keep the greatest possible sum of
    # right endpoints at each left sum. All nonempty sums are open.
    best=[-1]*scale
    best[0]=0
    for q in range(scale):
        if best[q]<0:
            continue
        for l,r in pairs:
            if q+l<scale:
                best[q+l]=max(best[q+l],best[q]+r)
    return max(best)<=scale


def interval_checks():
    total=ok=ties=0
    for scale in range(2,13):
        for pairs in systems(1,scale,3):
            total+=1
            if not admissible(pairs,scale):
                continue
            ok+=1
            # Exponentiate so that both estimates are entirely rational.
            mass=prod(Q(r,l) for l,r in pairs)
            ends=[0]+[r for l,r in pairs]
            n=len(pairs)
            endpoint=prod(1+Q(y-x,scale) for x,y in zip(ends,ends[1:]))
            upper=(1+Q(ends[-1],scale*n))**n
            assert mass<=endpoint<=upper
            if mass==upper:
                ties+=1
                m=Q(scale*n,ends[-1])
                assert m.denominator==1
                assert all(Q(l,scale)==j/(m+1) and Q(r,scale)==j/m
                           for j,(l,r) in enumerate(pairs,1))
    assert ties>0
    print('PC-MPRS-01-138 grid test:',total,'systems,',ok,'admissible,',ties,'equality cases.')
    count=0
    for m in range(1,33):
        for n in range(1,m+1):
            count+=1
            pairs=[(j*m,j*(m+1)) for j in range(1,n+1)]
            assert admissible(pairs,m*(m+1))
            assert prod(Q(r,l) for l,r in pairs)==(1+Q(1,m))**n
            assert all(pairs[j-1][1]<pairs[j][0] for j in range(1,n))
    print('PC-MPRS-01-140:',count,'predicted extremal configurations verified.')


def ratio_checks():
    # The fixed-point function c -> Phi(1-a*c) is decreasing.
    for a in [Q(1,20),Q(1,10),Q(1,4),Q(1,2)]:
        lo,hi=Q(0),Q(1)
        for _ in range(25):
            c=(lo+hi)/2
            z=1-a*c
            L,U=logbounds(1/z)
            if c<z*L/(1-z):
                lo=c
            elif c>z*U/(1-z):
                hi=c
            else:
                raise ArithmeticError('insufficient logarithm precision')
        assert hi-lo==Q(1,2**25) and hi<logbounds(1+a)[0]/a
    print('PC-MPRS-01-139: four strict comparisons certified at fixed-point enclosure width 2^-25.')


def one_jump_checks():
    previous=Q(0)
    for n in (1,2,4,8,16,32,64,128,256):
        low,high=logbounds(1+Q(1,n))
        assert previous<n*low<n*high<1
        previous=n*high
    # In the sharpness construction take I = log k. The two intervals
    # have product of endpoint ratios exactly k. Test the error bound
    # divided by exp(gamma), evaluated at the leftmost possible t.
    for k in (2,3,4,10,100):
        last=Q(1)
        for h in (2,4,8,16,32):
            delta=Q(1,k*h)
            t=1-delta**2
            small=delta/(k*t)
            assert delta**2<small<delta<t and delta/small/t==k
            error=1/(k*t)+delta/(t*(t-delta))-Q(1,k)
            assert 0<error<last
            last=error
    print('PC-MPRS-01-223: nine finite-union masses and 25 two-interval controls verified.')


if __name__=='__main__':
    certificate()
    one_jump_checks()
    interval_checks()
    ratio_checks()
    print('Exact finite checks passed. These tests do not prove the general theorems.')
