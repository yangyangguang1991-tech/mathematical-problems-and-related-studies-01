"""Recalculate the finite Padé certificates and independent digit/denominator checks."""
from fractions import Fraction
from functools import lru_cache
from math import gcd
import json


def last(n, r):
    while n % r == 0:
        n //= r
    return n % r


def pade_row(f, u, p=101):
    a = [[f(u+i-j) % p for j in range(1,u+1)] + [-f(u+i) % p] for i in range(1,u+1)]
    det = 1
    for j in range(u):
        pivot = next(i for i in range(j,u) if a[i][j])
        if pivot != j:
            a[j],a[pivot] = a[pivot],a[j]
            det = -det
        val = a[j][j]
        det = det * val % p
        inv = pow(val,-1,p)
        a[j] = [x*inv % p for x in a[j]]
        for i in range(u):
            if i != j and (step := a[i][j]):
                a[i] = [(x-step*y) % p for x,y in zip(a[i],a[j])]
    c = [1] + [row[-1] for row in a]
    return [det % p, sum(c) % p, sum(x*f(2*u+1-j) for j,x in enumerate(c)) % p]


def cover(indices, r, compact):
    # x = log_Y(q), main approximants are lifted at r*L and r^2*L.
    intervals = [(Fraction(4*s,3),Fraction(3*s)) for s in (r,r*r)]
    intervals += [(Fraction(2*(u+1),3),Fraction(u)) for u in indices]
    intervals.sort()
    assert intervals[0][0] < compact[0]
    end = intervals[0][1]
    for lo,hi in intervals[1:]:
        assert lo < end
        end = max(end,hi)
    assert compact[1] < end and compact[1] == r*compact[0]
    return [[str(l),str(h)] for l,h in intervals]


def run():
    f5 = lru_cache(None)(lambda n:last(n,5))
    f6 = lru_cache(None)(lambda n:last(n,6))
    fd = lru_cache(None)(lambda n:pow(last(n,10),4,10))
    orders5 = [18,24,34]
    ordersd = [34,46,63,81,101,138]
    cert5 = {u:pade_row(f5,u) for u in orders5}
    cert6 = {u:pade_row(f6,u) for u in (5,7)}
    certd = {u:pade_row(fd,u) for u in ordersd}
    assert list(cert5.values()) == [[1,17,69],[5,72,49],[22,25,82]]
    assert list(cert6.values()) == [[22,84,31],[22,54,31]]
    assert list(certd.values()) == [[45,4,39],[41,53,68],[38,31,80],[53,69,60],[64,83,45],[6,74,71]]
    vals = {}
    denom_checks = 0
    for r in range(3,19):
        for B in range(2,14):
            u, y = 0,B
            for m in range(3):
                main = Fraction(u,y-1)+Fraction(y,(y-1)**2)
                assert main.denominator == (y-1)**2
                denom_checks += 1
                h = (y**r-1)//(y-1)
                u = h*u+sum(j*y**(r-j) for j in range(1,r))
                y = y**r
    decomposition = 0
    for h in (0,1,2,3,7,12):
        for n in range(1,2401):
            u = n
            while u%10 == 0:
                u //= 10
            v = pow(u,h*n+1,10)
            if n%100 == 0:
                assert v == last(n//100,10)
            else:
                t = n+100
                while t%10 == 0:
                    t //= 10
                assert v == pow(t,h*(n+100)+1,10)
            w = n
            while w%3 == 0:
                w //= 3
            ternary = pow(w,h*n+1,3)
            expected = last(n,3) if h%2==0 else (1 if n%2 else 3-last(n//2,3))
            assert ternary == expected
            decomposition += 1
    triad_checks = 0
    for k in range(2,10):
        q = 1<<k
        for j in range(1,321):
            n = q*j-1
            t = (j&-j).bit_length()-1
            valuation = k+t+1
            modulus = 1<<(valuation+k)
            residue = sum(pow(n+i,n,modulus) for i in range(3)) % modulus
            assert (residue&-residue) == (1<<valuation)
            assert (residue>>valuation) == (-(j>>t))%q
            triad_checks += 1
    dchecks = 0
    for B in range(2,21):
        y,u = B,0
        for m in range(4):
            num = u*(y+1)+y+6
            den = y*y-1
            bound = 5*(B-1)
            for exp in range(m):
                t = 10**exp
                bound *= (112*t-1)*(10*t-1)*(38*t+1)
            assert bound % gcd(num,den) == 0
            u = (y**10-1)//(y-1)*u+sum(fd(i)*y**(10-i) for i in range(1,10))
            y = y**10
            dchecks += 1
    for r in (3,4):
        for n in range(1,10001):
            assert (last(n,r)+last(2*n,r))%2 == 1
    even_checks = 0
    examples = []
    for p in (5,7):
        for e in range(1,p-1,2):
            for center in range(1,p):
                assert sum(pow(center+i,e,p) for i in (-1,0,1)) % p
    for r in (4,8,10,14,20,28,50,70,98):
        for k in (1,2,3):
            q = r**k
            step = r**(k+1)//2
            for j in range(1,161):
                stripped = j
                deleted = k+1
                while stripped % r == 0:
                    stripped //= r
                    deleted += 1
                n = step*j-1
                divisor = r**deleted
                modulus = divisor*q
                residue = sum(pow(n+i,n,modulus) for i in range(3)) % modulus
                assert residue % divisor == 0
                block = residue//divisor
                assert block == q - stripped%q and block%r
                if r==10 and k==1 and j<=12:
                    examples.append([n,block])
                even_checks += 1
    r6_scales = [(2,6),(6,11),(8,15),(12,36)]
    r6_intervals = [(Fraction(d,2),t-d) for d,t in r6_scales]
    assert r6_intervals[0][0] < 2 and r6_intervals[-1][1] > 12
    assert all(a[1] > b[0] for a,b in zip(r6_intervals,r6_intervals[1:]))
    vals.update(pade_modulus=101,base5_rows=cert5,base6_rows=cert6,dresden_rows=certd,
                base6_open_intervals=[[str(a),str(b)] for a,b in r6_intervals],
                base5_open_intervals=cover(orders5,5,(10,50)),
                dresden_open_intervals=cover(ordersd,10,(20,200)),
                main_natural_denominators=denom_checks,decimal_and_ternary_splittings=decomposition,
                three_power_deep_checks=triad_checks,dresden_gcd_divisor_checks=dchecks,
                doubling_parity_checks=20000,good_even_deep_checks=even_checks,
                decimal_triad_progression_examples=examples)
    return vals


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
