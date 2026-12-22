"""Finite obstruction certificates for Bernoulli denominators. Standard library."""
if not __debug__:
    raise SystemExit("Please run with assertions enabled.")
from math import gcd, isqrt

cutoff = 4_000_000
small = bytearray([1]) * (cutoff + 1)
small[:2] = bytes(2)
for a in range(2, isqrt(cutoff) + 1):
    if small[a]:
        small[a*a::a] = bytes((cutoff-a*a)//a+1)

records = """7327657 3 67 7
48544121 3 17093
202029703 3 60889
7432339208719 3 278557 44029
104124649 3 751 109
72118729 3 239 127
4744297 3 503 131
4506937 3 193 139
75005713 3 3119 167
31815461 3 8887
35679139 3 2801 193
164504919713 3 3690437
28564009 3 421 257
10960009 3 1459 313
5575597 3 347 103
18885983617 3 40883 401
34631213 3 491 229
89353834081 3 51043 521
133489553 3 563 73
621644033292749 2 25057 23671
3061144307110551703729 3 621644033292749
17458241 3 613 89
78557207 3 661 653
4668478921 3 691 383
46354659937 3 2689 727
396485324677401403 3 72031 7043 2141
9815263 3 2161 757
109840721427977 3 1161443 821
131147801 3 829 113
390848699 2 326251
75049985484583 2 390848699
377801626929390823 3 75049985484583
4702664630197 3 689713 857
15174529 7 919 2
880060241 3 983 19
435502649 3 1031 397
7884161941 2 7019 193
2308766446154677 3 7884161941
848181715001 3 145861 1163
28277141 3 1259 1123
57400033 3 1297 461
4540035943 3 1373 1087
264136919719 3 10453 1409
1963384481 2 16741 733
1548733385688649 3 1963384481
8216407 2 2441 17
652662073639 3 8216407
26071141 3 1483 293"""
large = set()
for row in records.splitlines():
    p, a, *qs = map(int, row.split())
    assert len(set(qs)) == len(qs)
    assert pow(a, p-1, p) == 1
    F = 1
    for q in qs:
        assert (q <= cutoff and small[q]) or q in large
        t = p - 1
        assert t % q == 0
        while t % q == 0:
            F *= q
            t //= q
        assert gcd(pow(a, (p-1)//q, p)-1, p) == 1
    assert F*F > p
    large.add(p)

def witnesses(l):
    for p in range(2*l+1, cutoff+1, 2*l):
        if small[p] and gcd(p-1, 105)>1 and pow(2, 4*l, p)==1:
            yield p
    for p in sorted(large):
        if gcd(p-1, 105)>1 and pow(2, 4*l, p)==1:
            yield p

ells = [l for l in range(3, 1549, 2) if small[l]]
wins = [next(witnesses(l)) for l in ells]
print(len(ells), max(ells), sum(p>cutoff for p in wins), len(large))

# Small primes outside the sieve bound have short direct certificates.
additional = [(1549, 1592062201), (1553, 19846184569)]
initial=set(ells)
for ell,p in additional:
    assert ell<=cutoff and small[ell] and p>cutoff
    assert all(p % d for d in range(2,isqrt(p)+1))
    assert gcd(p-1,105)>1
    assert pow(2,4*ell,p)==1
    assert pow(2,ell,p)==p-1 and p>3
    initial.add(ell)
    print("Checked extra pair:",ell,p)

# If t cannot divide the odd part and 2^i t+1 is prime for i = 1, 2 or 3,
# then t cannot divide the index L. Use that premise to exclude new exponents.
def expand(excluded):
    rounds = []
    moves = []
    all_primes = [p for p in range(1549,100001,2) if small[p]]
    banned = set()
    previous = set(excluded)
    power_rows = []
    for ell in all_primes:
        row = [p for p in range(2*ell+1,cutoff+1,2*ell)
               if small[p] and pow(2,4*ell,p)==1]
        power_rows.append((ell,row))
    def propagate(e):
        for t in sorted(e):
            if any(small[a*t+1] for a in (2,4,8)):
                banned.add(t)
    propagate(previous)
    while True:
        marks=bytearray(cutoff+1)
        for t in banned:
            marks[t::t]=bytes([1])*(cutoff//t)
        increment=set()
        for ell,row in power_rows:
            if ell in previous:
                continue
            for p in row:
                if marks[p-1]:
                    t=next(t for t in sorted(banned) if (p-1)%t==0)
                    a=next(a for a in (2,4,8) if small[a*t+1])
                    moves.append((ell,p,t,a))
                    increment.add(ell)
                    break
        if not increment:
            break
        rounds.append(len(increment))
        previous.update(increment)
        propagate(increment)
    return rounds,previous,banned,moves

iterations,excluded,banned,moves = expand(initial)
print("Exclusions with new obstructions outside 3, 5 and 7:",sum(gcd(p-1,105)==1 for ell,p,t,a in moves))
print("Exclusion counts in successive rounds:", iterations)
print("Odd primes excluded through 100000:",len(excluded))
print("Primes excluded from L:",len(banned))
print("Least odd prime not excluded:",next(p for p in range(3,100001,2) if small[p] and p not in excluded))
print("Largest excluded odd prime:",max(excluded))
print("First six extensions (ell, witness, old prime, multiplier):",moves[:6])
for r in (2,4,8,16,32):
    value = 2*((1<<r)-1)
    index = 1 << (r//2)
    product = 1
    for i in range(1+r//2):
        p = (1<<i)+1
        if small[p]:
            product *= p
    assert product==value
    print("r",r,"least positive even index",index,"denominator",product)

# Round upwards after each division to give a rational upper bound.
scale = 10**12
upper = scale*15//64
for t in sorted(excluded):
    upper = (upper*(t-1)+t-1)//t
print("Upper density at most",upper,"/",scale)

# Valuation branches. Candidates from public FactorDB tables.
branch_records = """78519943 3 2 3 484691
1383751930212649 11 2 3 157 1559 78519943
81679753 15 2 3 7 11
10645257313 7 2 3 1657
4893972298219433321 3 2 5 47 73 1019 1753
5295124011028151 11 2 5 13 31 73 151
23233706849 7 2 11 67 547
499730013403129543 3 2 3 11 97 433 599
329790326521 7 2 3 5 1877 1464173
12147391 3 2 3 5 71
6301423 3 2 3 61
32392273 15 2 3 11 31
29369440103 5 2 62539 234809
6588622714946609 3 2 7 2003 29369440103
45092093 3 2 17 19
561653441 3 2 5 29
11654184323 5 2 11 61 2129
1240799816297 3 2 17 101 2161
22373457765765203287 7 2 3 7 2243 554467
434417855820434767471513 5 2 3 7 43 47 2267 503351
140623057 15 2 3 7 61
543905139889 7 2 3 11 2293
23249449 7 2 3 137
4268907439 3 2 3 2473 287701
192030161 3 2 5 7 137
5573809993 5 2 3 17 2521
155612167241 3 2 5 59 107 241
179654857 11 2 3 2633
95745567047959 11 2 3 73 139 2659
250398288859 10 2 3 41 73 2683
43014581 3 2 5 7 113
45737863 3 2 3 47 59
8786429 3 2 7 113
36893679273343 3 2 3 163 2789"""
for row in branch_records.splitlines():
    p, a, *qs = map(int, row.split())
    assert len(set(qs)) == len(qs)
    assert pow(a, p-1, p) == 1
    F = 1
    for q in qs:
        assert (q <= cutoff and small[q]) or q in large
        t = p - 1
        assert t % q == 0
        while t % q == 0:
            F *= q
            t //= q
        assert gcd(pow(a, (p-1)//q, p)-1, p) == 1
    assert F*F > p
    large.add(p)

more = {
    1559: 1383751930212649,
    1637: 81679753,
    1657: 10645257313,
    1753: 4893972298219433321,
    1759: 5295124011028151,
    1801: 23233706849,
    1811: 499730013403129543,
    1877: 329790326521,
    1901: 12147391,
    1913: 6301423,
    1979: 32392273,
    2003: 6588622714946609,
    2053: 45092093,
    2087: 561653441,
    2129: 11654184323,
    2161: 1240799816297,
    2243: 22373457765765203287,
    2267: 434417855820434767471513,
    2287: 140623057,
    2293: 543905139889,
    2357: 23249449,
    2473: 4268907439,
    2503: 192030161,
    2521: 5573809993,
    2557: 155612167241,
    2633: 179654857,
    2659: 95745567047959,
    2683: 250398288859,
    2719: 43014581,
    2749: 45737863,
    2777: 8786429,
    2789: 36893679273343,
}
for ell, prime in more.items():
    assert ell <= cutoff and small[ell] and prime in large
    assert any((prime-1) % t == 0 for t in banned)
    assert pow(2, 4*ell, prime) == 1
    assert ell not in excluded
start = excluded | set(more)
limit = 250000
ceiling = 16000000
prime_table = bytearray([1]) * (ceiling+1)
prime_table[:2] = bytes(2)
for j in range(2, isqrt(ceiling)+1):
    if prime_table[j]:
        prime_table[j*j::j]=bytes((ceiling-j*j)//j+1)
assert prime_table[:cutoff+1]==small

# If ell divides r, all primes p with 2^(2^s ell) = 1 (mod p) divide M_r.
# Precompute the first relevant s for each prime in the progression.
rows = {}
for ell in range(1559, limit+1, 2):
    if not prime_table[ell] or ell in start:
        continue
    row = []
    for p in range(2*ell+1, ceiling+1, 2*ell):
        if not prime_table[p]:
            continue
        residue = pow(2, 4*ell, p)
        for s in range(2, 6):
            if residue == 1:
                row.append((p,s))
                break
            residue = (residue*residue) % p
    rows[ell] = row

from functools import cache
trial = [t for t in range(2, isqrt(65536*limit+1)+1) if prime_table[t]]

@cache
def index_witness(q):
    if q <= ceiling:
        return prime_table[q] == 1
    assert q <= 65536*limit+1
    for p in trial:
        if p*p > q:
            return True
        if q % p == 0:
            return False
    return True

def branches(s):
    blocked = set(start)
    forbidden = {3,5,7}
    # Adding a t or an ell in a pass only uses previously established exclusions.
    while True:
        for t in blocked-forbidden:
            for j in range(1, {2:3, 3:5, 4:8, 5:16}[s]+1):
                multiplier = 1 << j
                q = 1 + multiplier*t
                if index_witness(q):
                    forbidden.add(t)
                    break
        marks=bytearray(ceiling+1)
        for t in forbidden:
            marks[t::t]=bytes([1])*(ceiling//t)
        fresh=set()
        for ell, row in rows.items():
            if ell in blocked:
                continue
            for p,first in row:
                if first > s:
                    continue
                if marks[p-1] or (s < 5 and (p-1) % (1 << (1 << s)) == 0):
                    fresh.add(ell)
                    break
        if not fresh:
            break
        blocked.update(fresh)
    from fractions import Fraction
    from math import prod
    mass = Fraction(scale * prod(t-1 for t in blocked),
                    (1 << (s+1)) * prod(blocked))
    bound = -(-mass.numerator // mass.denominator)
    smallest=next(t for t in rows if t not in blocked)
    print(s, len(blocked), len(forbidden), smallest, (1<<s)*smallest+1, bound)

    return mass

print("s, exponent exclusions, index exclusions, least remaining prime, k bound, density numerator")
combined = sum(branches(s) for s in range(2,6))
total = -(-combined.numerator // combined.denominator)
assert total == 24128898749
print("Total upper density at most", total, "/", scale)
assert total * 100000 < 2413 * scale
