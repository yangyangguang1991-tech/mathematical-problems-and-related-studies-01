"""Exhaust the original signed partitions and check an independent product of positive series."""
from collections import Counter, defaultdict
from itertools import count
from math import isqrt
import sys
from involution import Source, fixed_point, involution


def sources(bound, minimum=1):
    yield (),0
    for size in range(minimum,bound+1):
        for t in range((bound//size+1)//2):
            used = size*(2*t+1)
            for tail,extra in sources(bound-used,size+1):
                yield ((size,t),)+tail,used+extra


def convolve(left, right, bound):
    out = defaultdict(int)
    for (n,k),a in left.items():
        for (m,j),b in right.items():
            if m+n <= bound:
                out[n+m,k+j] += a*b
    return out


def marked(bound, scale, odd):
    result = {(0,0):1}
    for r in range(1,bound//scale+1,2 if odd else 1):
        factor = {(0,0):1}
        for d in range(1,bound//(scale*r)+1):
            factor[scale*r*d,2] = d
        result = convolve(result,factor,bound)
    return result


def product_model(bound):
    total = {(0,0):1}
    for level in count():
        scale = 2**level
        cap = bound//scale
        if cap == 0:
            break
        local = Counter(marked(cap,4,True))
        triangles = Counter((2*a*(a+1),0) for a in range(1+isqrt(cap))
                            if 2*a*(a+1) <= cap)
        pair = convolve(triangles,triangles,cap)
        for (n,k),c in convolve(marked(cap,8,False),pair,cap-1).items():
            local[n+1,k+1] += c
        total = convolve(total,{(n*scale,k):c for (n,k),c in local.items()},bound)
    return Counter(total)


def profile(obj):
    result = defaultdict(lambda:[0,0])
    for size,t in obj.blocks:
        scale = size & -size
        result[scale][0] += size*(2*t+1)
        result[scale][1] += 1
    return dict(result)


def verify(bound):
    totals = Counter()
    signed = Counter()
    fixed = Counter()
    for raw,n in sources(bound):
        source = Source(raw)
        image,labels = involution(source)
        back,_ = involution(image)
        assert back == source and profile(source) == profile(image)
        key = n,source.degree
        totals[key] += 1
        signed[key] += source.sign
        if labels is None:
            assert source.sign == -image.sign
        else:
            assert source == image and source.sign == 1
            assert fixed_point(labels) == source
            fixed[key] += 1
    assert signed == fixed == product_model(bound)
    print(f"Weight <= {bound}: {sum(totals.values())} original partitions, "
          f"{sum(fixed.values())} positive fixed points, "
          f"{(sum(totals.values())-sum(fixed.values()))//2} opposite-sign pairs.")
    print("All partner inverses, dyadic profiles and label inverses agree.")
    print("Signed counts = fixed points = coefficients of the independent positive product.")


if __name__ == "__main__":
    verify(int(sys.argv[1]) if len(sys.argv)>1 else 49)
