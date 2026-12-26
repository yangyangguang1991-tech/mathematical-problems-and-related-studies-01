"""Check onyx children in both directions and the finite probability law."""
from collections import Counter
from fractions import Fraction
from math import comb, factorial

def require(ok):
    if not ok:
        raise ArithmeticError("check failed")

def parent(i):
    y = 2*(3*i-2)+1
    step = 1
    while y%3 == 0:
        y //= 3
        step *= 2
    b = y*step
    z = b-1 if b%3 == 1 else b
    while z%3 != 1:
        z = 2*z//3
    return (z+2)//3

def up(z):
    return (3*z+1)//2

def children(m,n):
    previous = 3*m-2
    seen = False
    while True:
        z = up(previous)
        if z > 6*n-3:
            return
        if (previous-z)%2:
            if seen and z > 3:
                yield (z//2+2)//3
            seen = True
        previous = z

def check_tree(n):
    expected = [0]*(n+1)
    counts = []
    for m in range(1,n+1):
        c = 0
        for i in children(m,n):
            require(m<i<=n and expected[i]==0)
            expected[i] = m
            c += 1
        counts.append(c)
    require(sum(counts)==n-1)
    for i in range(2,n+1):
        require(expected[i] == parent(i))
    print("Tree size",n,"degree counts",sorted(Counter(counts).items()))
    tail = n
    worst = Fraction(0)
    for j in range(1,max(counts)+2):
        tail -= counts.count(j-1)
        worst = max(worst,abs(Fraction(tail,n)-Fraction(1,1<<j)))
    print("Largest tail error",worst)

def check_flips(j):
    counts = Counter()
    words = set()
    for m in range(1,(1<<j)+1):
        x = 3*m-2
        w = 0
        for _ in range(j):
            y = up(x)
            w = 2*w+((x-y)&1)
            x = y
        counts[w.bit_count()] += 1
        words.add(w)
    require(len(words)==1<<j)
    require([counts[i] for i in range(j+1)]==[comb(j,i) for i in range(j+1)])



def exact_residues(k, a, c, first):
    """Compare iteration with a subset sum in the full interval modulo B."""
    size = 1 << k
    modulus = a * 3**k
    lower = a * first + c
    upper = lower + a * size
    for _ in range(k):
        lower, upper = up(lower), up(upper)
    require(upper - lower == modulus)
    values = []
    for m in range(first, first + size):
        y = a * m + c
        for _ in range(k):
            y = up(y)
        require(lower <= y < upper)
        values.append(y)

    residues = [(c * 3**k * pow(2, -k, modulus)) % modulus]
    for j in range(k):
        weight = 3**j * pow(2, -j-1, modulus) % modulus
        residues += [(r + weight) % modulus for r in residues]
    lifted = sorted(lower + (r - lower) % modulus for r in residues)
    require(lifted == values)
    require(len(set(lifted)) == size)
    for ell in (1, 3, 6):
        q = 1 << ell
        require(Counter(y % q for y in values) ==
                Counter(y % q for y in lifted))
    return sum(v*v for v in Counter(y % 64 for y in lifted).values())


def check_words(k, ell, a, offset):
    """Compute centered phases as integers with common denominator B."""
    q = 1 << ell
    modulus = a * 3**k
    h = ell + 3
    ends = [0]
    while 2 * (3 * ends[-1] + 2*h) <= k:
        ends.append(3 * ends[-1] + 2*h)
    require(len(ends) >= 3)
    weights = [3**j * pow(2, -j-1, modulus) % modulus
               for j in range(ends[-1] + 1)]
    seen = [set() for _ in ends[1:]]
    for b in range(q):
        freq = b * modulus // q + offset
        theta = [(freq * w + modulus//2) % modulus - modulus//2
                 for w in weights]
        numerators = [3*x - 2*y for x, y in zip(theta, theta[1:])]
        require(all(u % modulus == 0 for u in numerators))
        word = [u // modulus for u in numerators]
        require(all(abs(d) <= 2 for d in word))
        used = set()
        for i, (lo, hi) in enumerate(zip(ends, ends[1:])):
            part = tuple(word[lo:hi])
            require(part not in seen[i])
            seen[i].add(part)
            if b:
                require(any(part))
            previous = lo - 8
            for j in range(lo, hi):
                if word[j] == 0:
                    continue
                if j - previous > 7 and j >= lo + 7:
                    positions = set(range(j-6, j+2))
                    require(positions.isdisjoint(used))
                    used.update(positions)
                    mass = sum(theta[t]**2 for t in positions)
                    require(91 * mass > 10 * modulus**2)
                previous = j
        energy = sum(u*u for u in theta)
        count = sum(1 for d in word if d)
        require(modulus**2 * count <= 25 * energy)
        groups = len(used) // 8
        require(314**2 * energy * 300 >=
                (306*groups + 5*count) * 100**2 * modulus**2)
    return len(seen) * q


def constants():
    ratio = sum(Fraction(4, 9)**j for j in range(7))
    require(9/ratio + 4 < Fraction(91, 10))
    pi_lower = Fraction(314, 100)
    require(19*pi_lower**2 / 182 > Fraction(51, 50))
    require(pi_lower**2 / 500 > Fraction(1, 60))
    # The first five terms of exp(4) already exceed 32.
    require(sum(Fraction(4**j, factorial(j)) for j in range(5)) > 32)
    rate = Fraction(51, 100)
    require((1+rate) * Fraction(3, 5) - rate == Fraction(99, 250))
    require((1+rate) / 3 - rate == -Fraction(1, 150))


def check_windows():
    constants()
    energy = sum(exact_residues(k, a, c, start)
                 for k in range(4, 13) for a, c in ((1, 0), (3, -2))
                 for start in (1, 17, (1 << k) + 2))
    print("Sum of collision counts modulo 64 over 54 intervals", energy)
    count = sum(check_words(k, ell, a, v)
                for k in (224, 640) for ell in (3, 6, 9)
                for a in (1, 3) for v in (-17, 0, 1, 14))
    print("Frequency words checked for separation and grouping", count)


for j in range(1,17):
    check_flips(j)
print("All change words through length 16 occur once on each initial half-period.")
for n in [2,17,729,100000,531441]:
    check_tree(n)
check_windows()
