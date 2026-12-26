"""Enumerate first balanced meetings with a bounded common odd count."""
from math import prod
from collections import Counter

def require(ok):
    if not ok:
        raise ArithmeticError("verification failed")

def step(x,q):
    return (q*x+1)//2 if x%2 else x//2

def walk(x,q,c,n):
    u,v = x,x+c
    a,b = [],[]
    for t in range(n):
        if u%2:
            a.append(t)
        if v%2:
            b.append(t)
        u,v = step(u,q),step(v,q)
        if u == v and len(a) == len(b):
            return (tuple(a),tuple(b))
    return None

def duration(q,k,c):
    return abs(c)*(q+1)**k*prod(1+q**j for j in range(1,k))

def order(q):
    h = 2
    r = 1
    while h != 1:
        r += 1
        h = (2*h)%q
    return r

def lower_test(q,k,c,r):
    return ((q-2) << (r+k-1)) <= (abs(c)*(q-2)+1)*q**k-2**k

def search(q,k,c=1):
    # Exhaust all merged pairs of lists with k odd steps on each side.
    r = order(q)
    if not lower_test(q,k,c,r):
        return []
    m = duration(q,k,c)
    scales = [q**(k-j-1) for j in range(k)]
    found = []
    def expand(a,b,res,first):
        if not res:
            if len(a) == len(b) == k:
                n = max(a[-1], b[-1])+1
                require((1<<(n-1)) <= m and abs(a[-1]-b[-1])%r == 0)
                # Reconstruct one starting residue by lifting one binary digit at a time.
                x = 0
                for t in range(n):
                    y = x
                    for _ in range(t):
                        y = step(y,q)
                    if (y%2 == 1) != (t in a):
                        x += 1<<t
                require(walk(x,q,c,n) == (a,b))
                found.append((a,b))
            return
        high = (res & -res).bit_length()-1
        if first > high:
            return
        i,j = len(a),len(b)
        if i<k:
            expand(a+(high,),b,res-(scales[i]<<high),high+1)
        if j<k:
            expand(a,b+(high,),res+(scales[j]<<high),high+1)
        if i<k and j<k:
            for t in range(first,high):
                expand(a+(t,),b+(t,),res+((scales[j]-scales[i])<<t),t+1)
    expand((),(),c*q**k,0)
    require(len(set(found)) == len(found))
    return found


def compare_layers(m):
    # Direct prefix enumeration using the final block of halvings.
    q = 2**m + 1
    period = 2*m
    first_time = 4*m-1
    totals = []
    for h in range(1,2*m):
        n = h+period
        starts = []
        for x in range(1<<h):
            u,v = x,x+1
            i = j = 0
            for _ in range(h):
                i += u&1
                j += v&1
                u,v = step(u,q),step(v,q)
            if i == j:
                continue
            z = u if i>j else v
            odd_slope = q**max(i,j)
            y = x
            for index in range(period):
                if z&1:
                    y += 1<<(h+index)
                    z += odd_slope
                z //= 2
            pair = walk(y,q,1,n)
            if pair and max(pair[0][-1],pair[1][-1]) == n-1:
                starts.append(y)
        if starts:
            totals.append((n,starts))
    X = 1<<m
    candidate = 4*X**3-17*X**2//4+4*X-4
    require(totals == [(first_time,[candidate])])
    print("Exact first layer",q,first_time,candidate)

def backward_window(m):
    """Enumerate both word lists backwards, without a bound on their weight."""
    q = (1 << m) + 1
    cap = 5*m - 4
    powers = [1 << z for z in range(cap)]
    positions = {}
    for s, z in enumerate(powers):
        positions.setdefault(z % q, []).append(s)
    hits = []

    def extend(a, b, carry):
        # a and b are in decreasing order. No symbolic case table is used.
        if a[-1] == 0 or b[-1] == 0:
            if abs(carry) == 1:
                hits.append((a[::-1], b[::-1], carry))
            return
        for j in range(b[-1]):
            for i in positions.get((powers[j] - carry) % q, ()):
                if i >= a[-1]:
                    break
                value, rem = divmod(carry+powers[i]-powers[j], q)
                require(rem == 0)
                extend(a+(i,), b+(j,), value)

    # Use every possible final position and every earlier position of B.
    for end in range(1, cap):
        for other in range(end):
            carry, rem = divmod(powers[end] - powers[other], q)
            if not rem:
                extend((end,), (other,), carry)
    pair1 = ((2,2*m-2,3*m-1,4*m-2),(0,1,m,2*m-2),1)
    pair2 = ((2,m,m+1,4*m),(0,1,m+2,2*m),1)
    require(sorted(hits) == sorted([pair1, pair2]))
    for a,b,c in hits:
        length = a[-1]+1
        # Compute the input from A, then follow both orbits.
        inv = pow(q, -1, 1 << length)
        start = -sum((inv**i) << z for i,z in enumerate(a,1)) % (1 << length)
        require(walk(start or (1 << length), q, c, length) == (a,b))


def special_checks():
    for m in range(5,49):
        backward_window(m)
    print("Two classes through time 5m-4 for each m from 5 through 48.")
    for m in range(5,9):
        compare_layers(m)
    for m in range(5,16):
        x = 1<<m
        q = x+1
        p1 = ((2,2*m-2,3*m-1,4*m-2),(0,1,m,2*m-2))
        p2 = ((2,m,m+1,4*m),(0,1,m+2,2*m))
        require(walk(4*x**3-17*x*x//4+4*x-4,q,1,4*m-1)==p1)
        for k in (1,2,3):
            require(not search(q,k))
        require(set(search(q,4)) == {p1,p2})
    print("Tests for the two pairs of weight-four lists passed through exponent 15.")

def main():
    special_checks()
    for q in range(3,22,2):
        for c in (-3,1,2,4):
            direct = set()
            for x in range(1<<11):
                hit = walk(x,q,c,11)
                if hit and len(hit[0]) <= 4:
                    direct.add(hit)
            series = {ab for k in range(1,5) for ab in search(q,k,c)
                      if max(ab[0][-1],ab[1][-1]) < 11}
            require(direct == series)
    print("Direct comparison through 11 steps for common odd counts at most four passed.")
    for k in range(1,6):
        counts = Counter()
        for q in range(3,1002,2):
            counts[q] = len(search(q,k))
        print("Odd count",k,"total",sum(counts.values()))
        print("Nonempty multipliers and numbers of classes",
              [(q,v) for q,v in sorted(counts.items()) if v])
    for q in [59,67,83,87]:
        r = order(q)
        k = 1
        while not lower_test(q,k,1,r):
            k += 1
        print("Multiplier",q,"order",r,"required count at least",k,"time at least",k+r)

if __name__ == "__main__":
    main()
