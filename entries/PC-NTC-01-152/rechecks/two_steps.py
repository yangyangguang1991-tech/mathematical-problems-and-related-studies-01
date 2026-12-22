"""Squares in the stated exponent box and two-odd-step residue classes."""
from math import isqrt

def squares(limit):
    # Bit ell in row c for p means that c - 4*2^ell is a square mod p.
    powers = [1 << j for j in range(limit+1)]
    primes = (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
    data = []
    for p in primes:
        bits = [0]*p
        for e in range(1, limit):
            bits[(4*powers[e])%p] |= powers[e]
        qr = {x*x%p for x in range(p)}
        rows = [sum(bits[(c-r)%p] for r in qr) for c in range(p)]
        data.append((p,rows))
    residues = [[x%p for x in powers] for p,_ in data]
    survived = verified = hits = 0
    for u in range(2, limit+1):
        base = 4*powers[u]
        top = powers[u]-2
        terms = [[rows[(base+(x-1)**2)%p] for x in range(p)] for p,rows in data]
        # A single pass over t. Use the precomputed residues of the powers.
        for t in range(1,limit+1):
            mask = top
            for col, xx in zip(terms,residues):
                mask &= col[xx[t]]
                if not mask:
                    break
            if not mask:
                continue
            survived += 1
            part = base+(powers[t]-1)**2
            while mask:
                bit = mask & -mask
                mask -= bit
                val = part-4*bit
                w = isqrt(val)
                verified += 1
                if w*w == val:
                    hits += 1
                    yield t,u,bit.bit_length()-1,w
    print("Box:",limit,"surviving pairs:",survived,"integer tests:",verified,"squares:",hits)

def classes(t,u,e,w):
    for sign in (1,-1):
        q = (w+sign*(2**t-1))//2
        if q < 3 or q%2 == 0 or t >= (u if sign==1 else e):
            continue
        x1,y1 = (t,0) if sign == 1 else (0,t)
        n = u+1
        X = -(q*(1<<x1)+(1<<u))*pow(q,-2,1<<n) % (1<<n)
        x,y = X,X+1
        left,right = [],[]
        for i in range(n):
            if x%2:
                left.append(i)
                x = q*x+1
            if y%2:
                right.append(i)
                y = q*y+1
            x //= 2
            y //= 2
            assert (x == y and len(left) == len(right)) == (i==u)
        assert left == [x1,u] and right == [y1,e]
        yield q,n,X,x

def main(limit):
    rows = set()
    good = 0
    for t,u,e,w in squares(limit):
        if u == t+1 and e == t:
            assert w == (1<<t)+1
            continue
        if t == 1 and u == 2*e:
            assert w == (1<<(e+1))-1
            if e > 1:
                assert list(classes(t,u,e,w)) == [(2**e-1,u+1,2**e+1,2**(e-1))]
                good += 1
            continue
        if u == 2*t+1 and e == t:
            assert w == 3*(1<<t)-1
            assert list(classes(t,u,e,w)) == [(2**(t+1)-1,u+1,2**t,2**t)]
            good += 1
            continue
        rows.add((t,u,e,w))
    assert good == limit//2-1+(limit-1)//2
    assert rows == {(1,5,1,11),(1,13,1,181),(2,9,3,45),(2,13,2,181),
                    (3,5,1,13),(3,6,2,17),(4,7,1,27),(5,10,2,71)}
    for row in sorted(rows):
        print(row,list(classes(*row)))
    print("Mersenne cases replayed:",good)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main(2048)
