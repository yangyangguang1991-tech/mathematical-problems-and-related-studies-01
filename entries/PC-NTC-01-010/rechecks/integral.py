"""A certified uniform Beatty range, using the entire exponential integral.
Python 3.11+, integer arithmetic only. No input tables are needed.
"""
from hashlib import sha256

def check(z):
    if not z:
        raise ArithmeticError("failed certificate")

def enclose():
    x=65536
    p=7*x//5
    scale=1<<(3*x+100)
    v=0
    for j in range(4*x,0,-1):
        # Approximate v_j=(x/j)(1/j-v_{j+1}) on this binary grid.
        v=(x*(scale//j-v))//j
    S=1<<p
    a=(v*S)//scale
    lo,hi=a-3,a+4
    check(0<lo<hi<16*S)
    shift=320
    den=S<<shift
    loTerm=hiTerm=L=U=S
    for j in range(1,321):
        loTerm=(loTerm*lo)//(den*j)
        hiTerm=-((-hiTerm*hi)//(den*j))
        L+=loTerm
        U+=hiTerm
    U+=2*(-((-hiTerm*hi)//(den*321)))
    for _ in range(shift):
        L=(L*L)>>p
        U=-((-U*U)>>p)
    return L,U,S*x

def first_gap(L,U,D):
    # Endpoints of the running Farey interval. Each step batches
    # identical Stern-Brocot comparisons without crossing a data endpoint.
    a,b,c,d=0,1,1,0
    loL,loR=L,D
    hiL,hiR=U,D
    groups=0
    while True:
        if loL>=loR:
            n=loL//loR
            a+=n*c
            b+=n*d
            loL-=n*loR
            hiL-=n*hiR
        elif hiR>=hiL:
            n=hiR//hiL
            c+=n*a
            d+=n*b
            loR-=n*loL
            hiR-=n*hiL
        else:
            break
        groups+=1
    check(c*b-a*d==1)
    check(a*D<=L*b and U*d<=c*D)
    check(L*(b+d)<D*(a+c)<U*(b+d))
    return a,b,c,d,groups

def run():
    L,U,D=enclose()
    check(D<L<U<2*D)
    scale=10**10700
    block=L*scale//D
    check(block==U*scale//D)
    print("10700-place floor, hex digest:",sha256(format(block,"x").encode("ascii")).hexdigest())
    a,b,c,d,groups=first_gap(L,U,D)
    limit=a+b+c+d-2
    e=(limit.bit_length()-1)*30103//100000
    while limit<10**e:e-=1
    while limit>=10**(e+1):e+=1
    check(10**e<=limit<10**(e+1))
    print("Stern-Brocot batches:",groups)
    print("Certified through at least 10^"+str(e))
    print("First 12 digits of the optimal uniform limit:",limit//10**(e-11))
    for key,z in zip(("L","U","D","a","b","c","d","limit"),(L,U,D,a,b,c,d,limit)):
        print(key,hex(z))
if __name__=="__main__":
    run()
