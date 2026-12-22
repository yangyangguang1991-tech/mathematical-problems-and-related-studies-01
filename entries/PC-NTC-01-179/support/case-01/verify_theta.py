"""Compare all 8,193 theta coefficients from degree 0 through degree 8,192."""
from math import isqrt

bound = 8192

def theta(family, scale):
    if family == 2:
        return {scale*n*n: 2 for n in range(1, isqrt(bound//scale)+1, 2)}
    values = {0: 1}
    for n in range(1, isqrt(bound//(4*scale))+1):
        values[4*scale*n*n] = -2 if family == 4 and n % 2 else 2
    return values

def pentagonal(step):
    values = {0: 1}
    j = 1
    while step*j*(3*j-1)//2 <= bound:
        for side in (-1, 1):
            exponent = step*j*(3*j+side)//2
            if exponent <= bound:
                values[exponent] = -1 if j % 2 else 1
        j += 1
    return values

def accumulate(total, left, right, coefficient, shift=0):
    for i, a in left.items():
        for j, b in right.items():
            k = shift+i+j
            if k <= bound:
                total[k] += coefficient*a*b

total = [0]*(bound+1)
for family, coefficient in [(3,1), (4,-1), (2,-1)]:
    accumulate(total, theta(family,1), theta(family,11), coefficient)
accumulate(total, pentagonal(8), pentagonal(88), -4, 4)
for degree, residual in enumerate(total):
    assert residual == 0, (degree, residual)
print("Theta product residual: 8193 exact zero coefficients (s^0 through s^8192).")
