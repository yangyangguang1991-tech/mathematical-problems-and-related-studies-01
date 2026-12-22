"""Exact waits, limit pairs, local heights and their probabilities for A264597."""
import argparse
import json
from fractions import Fraction
from math import gcd, isqrt, lcm


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def factors(n):
    result = {}
    p = 2
    while p*p<=n:
        while n%p==0:
            result[p] = result.get(p,0)+1
            n //= p
        p = 3 if p==2 else p+2
    if n>1:
        result[n] = 1
    return result


def divisors(n):
    ds = [1]
    for p,e in factors(n).items():
        ds = [d*p**i for d in ds for i in range(e+1)]
    return sorted(ds)


def double(c):
    """Whether two ordinary inverse-coordinate sums differ by exactly c."""
    if c<2:
        raise ValueError("modulus must be at least 2")
    if c in (70,105,190,210):
        return False
    f = factors(c)
    return any(e>1 for e in f.values()) or sum(p>=5 for p in f)>=2


def root_sums(n,c):
    return sorted({r+pow(r,-1,c) for r in range(1,c)
                   if gcd(r,c)==1 and (r*r-n*r+1)%c==0})


def next_wait(n,m):
    if n<2 or m<0:
        raise ValueError("use trace >= 2 and column >= 0")
    if n==2:
        return {"internal":m==0,"next":None,"wait":None}
    if n==3:
        return {"internal":False,"next":None,"wait":None}
    if m==0:
        return {"internal":True,"next":1,"wait":1}
    at_m = False
    following = None
    # For a jump in any column j>=m, equation n=jc+r+h gives mc<=n-2.
    for c in range(2,(n-2)//m+1):
        for s in root_sums(n,c):
            j = (n-s)//c
            if j==m:
                at_m = True
            elif j>m and (following is None or j<following):
                following = j
    if not at_m:
        return {"internal":False,"next":None,"wait":None}
    return {"internal":True,"next":following,"wait":None if following is None else following-m}


def valuation(n,p):
    if n==0:
        raise ValueError("valuation(0) is infinite")
    e = 0
    while n%p==0:
        n //= p
        e += 1
    return e,n


def local_height(n,p):
    if not prime(p):
        raise ValueError("expected a prime")
    if p==2 and n%2:
        return 0
    disc = (n//2)**2-1 if p==2 else n*n-4
    if disc==0:
        return "infinity"
    e,u = valuation(disc,p)
    if e%2:
        return e
    if p==2:
        if u%4==3:
            return e+1
        return e+2 if u%8==5 else "infinity"
    return "infinity" if pow(u%p,(p-1)//2,p)==1 else e


def height_mass(parity,p,e):
    if not prime(p) or (e!="infinity" and (not isinstance(e,int) or e<0)):
        raise ValueError("expected a prime and nonnegative height or infinity")
    if p==2:
        if parity=="odd":
            return Fraction(int(e==0))
        special = {1:Fraction(1,2),3:Fraction(1,4),"infinity":Fraction(1,24)}
        if e in special:
            return special[e]
        if e<5:
            return Fraction(0)
        return Fraction(1,2**(e-(2 if e%2 else 1)))
    if e=="infinity":
        return Fraction(p-3,2*p)+Fraction(1,p*(p+1))
    if e==0:
        return Fraction(p-1,2*p)
    return Fraction((2 if e%2 else 1)*(p-1),p**(e+1))


def finite_shape_allowed(parity,h):
    v = valuation(h,2)[0]
    return v==0 if parity=="odd" else v in (1,3) or v>=5


def reciprocal_denominator(x):
    return x.denominator if x.numerator==1 and x.denominator>=2 else None


def minimal_shape(parity,a,b):
    d = lcm(a,b)
    h = valuation(d,2)[0]
    if parity=="odd":
        return d if h==0 else None
    return d*2 if h in (0,2,4) else d


def limit_pair(parity,start,wait):
    start,wait = Fraction(start),Fraction(wait)
    if start<0 or wait<0:
        return {"possible":False}
    if start==wait==0:
        return {"possible":True,"case":"origin"}
    if wait==0:
        c = reciprocal_denominator(start)
        return {"possible":bool(c and (parity=="even" or c%2) and double(c)),
                "case":"unit wait","denominator":c}
    a = reciprocal_denominator(start+wait)
    if a is None:
        return {"possible":False}
    if start==0:
        return {"possible":finite_shape_allowed(parity,a),"case":"zero start","finite_shape":a}
    b = reciprocal_denominator(start)
    if b is None or a>=b:
        return {"possible":False}
    d = minimal_shape(parity,a,b)
    if d is None:
        return {"possible":False,"case":"parity excludes an endpoint"}
    obstruction = next((k for k in divisors(d) if a<k<b),None)
    return {"possible":obstruction is None,"first_denominator":b,"next_denominator":a,
            "finite_shape":d,"intermediate_divisor":obstruction}


def local_class(p,h,cap):
    if h>=cap:
        return 2,p**cap
    if p==2:
        if h==0:
            return 1,2
        if h==1:
            return 0,4
        if h%2:
            t = 1+2**(h-1)
        else:
            s = h-2
            t = 1+2**(s-1)*(1 if s==4 else 5)
        return 2*t,2**(h+1)
    if h==0:
        blocked = next(a for a in range(p) if pow((a*a-4)%p,(p-1)//2,p)==p-1)
        return blocked,p
    a = 1 if h%2 else next(r for r in range(1,p) if pow(r,(p-1)//2,p)==p-1)
    return 2+a*p**h,p**(h+1)


def shape_progression(parity,d,cutoff):
    if d<1 or cutoff<2 or not finite_shape_allowed(parity,d):
        raise ValueError("finite divisor shape incompatible with parity, or cutoff below 2")
    f = factors(d)
    residue,period = 0,1
    for p in range(2,cutoff+1):
        if not prime(p):
            continue
        e = 1
        while p**(e+1)<=cutoff:
            e += 1
        a,m = local_class(p,f.get(p,0),e)
        step = (a-residue)*pow(period,-1,m) % m
        residue += period*step
        period *= m
    return {"residue":residue,"modulus":period,"cutoff":cutoff,"shape":d}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action",required=True)
    wait = actions.add_parser("wait",help="next internal drop after the given column")
    wait.add_argument("trace",type=int)
    wait.add_argument("column",type=int)
    pair = actions.add_parser("pair",help="decide a limiting (start,wait) pair")
    pair.add_argument("parity",choices=("odd","even"))
    pair.add_argument("start",type=Fraction)
    pair.add_argument("wait",type=Fraction)
    dbl = actions.add_parser("double",help="test for two ordinary sums separated by the modulus")
    dbl.add_argument("modulus",type=int)
    shape = actions.add_parser("realize",help="CRT progression matching divisors of D through cutoff")
    shape.add_argument("parity",choices=("odd","even"))
    shape.add_argument("D",type=int)
    shape.add_argument("cutoff",type=int)
    mass = actions.add_parser("mass",help="local height's probability in the specified parity")
    mass.add_argument("parity",choices=("odd","even"))
    mass.add_argument("prime",type=int)
    mass.add_argument("height",help="nonnegative integer or infinity")
    args = parser.parse_args()
    try:
        if args.action=="wait":
            result = next_wait(args.trace,args.column)
        elif args.action=="pair":
            result = limit_pair(args.parity,args.start,args.wait)
        elif args.action=="double":
            result = {"modulus":args.modulus,"two_sums":double(args.modulus)}
        elif args.action=="realize":
            result = shape_progression(args.parity,args.D,args.cutoff)
        else:
            height = args.height if args.height=="infinity" else int(args.height)
            result = {"probability":str(height_mass(args.parity,args.prime,height))}
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
