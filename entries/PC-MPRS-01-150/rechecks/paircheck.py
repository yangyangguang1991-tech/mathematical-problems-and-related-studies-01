"""Independent finite cross-checks for effective.py. Standard library.
Run with python -B paircheck.py, without -O.
"""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from math import isqrt
from itertools import count
from random import Random
import json
import effective as core

def traces(e, m, r, c, n):
    # Track the two physical integer iterates. Do not use the affine pair update.
    hist = Counter()
    gap_sum = dep_sum = 0
    words = set()
    for x in range(e**n):
        ends = [x, x + c]
        degrees = [0, 0]
        order = 0
        word = []
        for _ in range(n):
            was_equal = degrees[0] == degrees[1]
            word.append(ends[order] % e)
            for j in (0, 1):
                y = ends[j]
                rem = y % e
                degrees[j] += int(rem != 0)
                ends[j], check = divmod((m if rem else 1)*y+r[rem], e)
                assert check == 0
            if degrees[0] != degrees[1]:
                order = int(degrees[1] < degrees[0])
                dep_sum += int(was_equal)
        if ends[0] == ends[1] and degrees[0] == degrees[1]:
            words.add(tuple(word))
        else:
            s = abs(degrees[1]-degrees[0])
            gap_sum += s
            hist[s, ends[1-order] - m**s * ends[order]] += 1
    assert gap_sum == dep_sum
    return hist, gap_sum, words

def pi_bounds():
    # pi/4 = atan(1/2)+atan(1/3) by the tangent addition formula.
    def parts(a):
        x = sum(Q((-1)**i, (2*i+1)*a**(2*i+1)) for i in range(100))
        return x, x+Q(1,201*a**201)
    u,v = parts(2)
    s,t = parts(3)
    return 4*(u+s),4*(v+t)

def ceiling_root(x, k, bits):
    # k is a power of two. Iterate integer square roots.
    num = x.numerator * 2**(k*bits)
    den = x.denominator
    z = num // den
    a = k
    while a > 1:
        assert a % 2 == 0
        z = isqrt(z)
        a //= 2
    return Q(z + (z**k * den < num),2**bits)

def constants(row):
    e,m,r = row['ell'],row['m'],row['residues']
    C = row['constants']
    for c, seq in C['words'].items():
        assert tuple(seq) in traces(e,m,r,int(c),len(seq))[2]
    w = Q(C['w'])
    k = C['q_denominator']
    bits = C['bits']
    def upper(x):
        return ceiling_root(Q(x), k, bits)
    for p,key in [(1,'phi'),(2,'phi2')]:
        z = (upper(Q(1,e)**p)+(e-1)*upper(Q(m,e)**p))/e
        assert z == Q(C[key]) < 1
    a = 1/(1-Q(C['phi'])/w)
    cstar = C['a_star']
    R = max(map(abs,r))
    G = 2*e**2*((1+cstar)*w/(1-w)**2 + w*(1+w)/(1-w)**3)
    B = upper(Q(2*R,e))*a*(1+G)/w
    J = -(-2*B//1)
    L = J**k
    assert L == int(C['L'],0)
    assert (2*B)**k <= L
    x, rounds = L, 0
    H = max([1] + [len(word) for word in C['words'].values()])
    def ilog(b):
        return next(i for i in count(0) if e**(i+1)>b)
    while x > Q(C['C0']):
        H += ilog(x)+2+ilog((m*x+R)//e)
        x = (m*x+R*(e+1))//(e*e)
        rounds += 1
    assert H == C['H'] and rounds == C['rounds']
    assert 2*(H*e**H+(a+B)/J) <= 2**C['CN_exponent']

def check(row):
    e,m,r,c = row['ell'],row['m'],row['residues'],row['c']
    sys = core.System(e,m,r)
    res, C = row['result'], row['constants']
    n, k, w = res['n'], C['q_denominator'], Q(C['w'])
    constants(row)
    hist = Counter({(0,c):1})
    samples = 0
    for j in range(n+1):
        if j:
            hist = sys.advance(hist)
        raw, gap, absorbed = traces(e,m,r,c,j)
        assert raw == hist
        assert sum(hist.values()) + len(absorbed) == e**j
        samples += e**j
    f = Q(sum(hist.values()), e**n)
    L = Q(gap, e**n)
    V = sum(cnt*w**s*next(t for t in count(0) if t**k*m**s>=abs(d))
            for (s,d),cnt in hist.items())/e**n
    assert Q(res['f']) == f and Q(res['EM_lower']) == L
    assert Q(res['V_upper']) == V
    EM = res['EM_upper']
    K = C['CN_exponent']
    assert Q(EM['base'])==L and Q(EM['coefficient'])==f+V and EM['exponent']==K
    part = res['kappa_upper']
    assert part['exponent']==K
    lo,hi = pi_bounds()
    if L:
        aa = Q(res['kappa_lower']) / L
        bb = Q(part['base']) / L
        assert 0<aa<=bb
        assert aa**2*(e-1)*hi <= e**2 <= bb**2*(e-1)*lo
        assert Q(part['coefficient']) == bb*(f+V)
    return samples

def main():
    assert __debug__
    data = json.loads(Path(__file__).with_name('effective.txt').read_text(encoding='utf-8-sig'))
    assert data==core.test_cases()
    print('Original JSON equals fresh self-test.')
    samples = [check(row) for row in data['cases']]
    print('Physical trajectory counts through all depths',samples,sum(samples))
    assert sum(samples)==28727
    extra = core.enclose(3,5,1,n=5)
    assert extra['constants']['q_denominator']>4
    print('Weak drift k and sample size',extra['constants']['q_denominator'],check(extra))
    capped = core.enclose(3,4,5,[0,5,10],n=7,target_bits=4)
    c = capped['result']
    assert c['n']==7 and not c['target_reached']
    assert {k:v for k,v in c.items() if not k.startswith('target_')}==data['cases'][2]['result']
    empty = core.bounds(core.System(3,2),dict(k=4,w=Q(99,100),K=100000),
                        7,Counter(),3**7,target_bits=5)
    assert empty['target_reached']
    print('Horizon cap and synthetic zero-width stop passed.')
    rng = Random(1412)
    for _ in range(1000):
        a = Q(rng.randrange(10**12),rng.randrange(1,10**12))
        b = Q(rng.randrange(10**12),rng.randrange(1,10**12))
        t = rng.randrange(20)
        assert core.scaled_at_most(a,t,b) == (a*2**t<=b)
        k = 2**rng.randrange(1,7)
        bits = rng.randrange(1,30)
        lo, hi = core.root_box(a,k,bits)
        assert hi==ceiling_root(a,k,bits)
        assert lo**k <= a <= hi**k and hi-lo<=Q(1,2**bits)
    print('1000 scaled comparisons and root enclosures passed.')

if __name__ == '__main__':
    main()
