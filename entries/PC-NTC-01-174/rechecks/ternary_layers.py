"""Independent finite part of the proof for two ternary digits."""
import itertools
from collections import Counter
if not __debug__:
    raise SystemExit('Use ordinary Python without -O.')

def standard(xs):
    x0 = min(xs)
    return tuple(sorted({x-x0 for x in xs}))

def advance(xs, K, phase):
    nums = {2*x + K*i - j + phase for x in xs for i in range(2) for j in range(2)}
    return standard([x//3 for x in nums if x % 3 == 0])

def covered(xs, length):
    return any(b-a+1 == length for a,b in zip(xs, xs[length-1:]))

# Generate directly in increasing order without bit masks.
def shapes(prefix):
    yield prefix
    for y in range(prefix[-1]+1,18):
        if len(prefix) >= 2 and prefix[-2]+2 == y:
            continue
        yield from shapes((*prefix,y))

# Reverse edges and eliminate all vertices whose last possible edge disappears.
vertices = set(shapes((0,)))
parents = {v: [] for v in vertices}
degree = Counter()
for v in vertices:
    for b in range(3):
        w = advance(v,16,b)
        if w in vertices:
            parents[w].append(v)
            degree[v] += 1
wave = {v for v in vertices if not degree[v]}
sizes = [len(vertices)]
while wave:
    vertices -= wave
    sizes.append(len(vertices))
    more = set()
    for w in wave:
        for v in parents[w]:
            degree[v] -= 1
            if not degree[v]:
                more.add(v)
    wave = more
assert vertices == {(0,), (0,8,16)} | {(0,h) for h in range(1,18)}
assert sizes == [30122,15609,9116,4482,1919,1119,800,489,298,238,184,
                 142,110,89,77,63,51,43,37,33,22,19]
print("Survivors by iteration",sizes)

# Use endpoint residues directly and the normalized remainder table R.
def edges(k,x,a):
    R = [0,a,a+1]
    for i in range(3):
        j = ((2**k)*i+x)%3
        h = k + int(j!=0) - int(i!=0)
        num = (1 if j==0 else 2)*x + R[j] - (2**h)*R[i]
        assert num % 3 == 0
        yield h,num//3,(i*j!=0)

def admissible(k,x,a,n,prev):
    mod = 3**(n-1)
    if not all((y%mod,a%mod) in prev[h] for h,y,_ in edges(k,x,a) if 3<=h<=5):
        return False
    if k!=4:
        return True
    front = {x}
    for _ in range(n):
        front = {y for v in front for h,y,ok in edges(4,v,a) if ok}
        if standard(front) not in vertices:
            return False
    return True

data = {k:{(0,0)} for k in (3,4,5)}
for n,expected in enumerate([(3,3,3),(27,21,27),(207,132,207),(1113,592,1155),
                             (2472,1012,2968),(772,100,1340),(4,0,0)],1):
    mod = 3**(n-1)
    nxt = {}
    for k in data:
        nxt[k] = set()
        for v,w in data[k]:
            for x in range(v,3*mod,mod):
                for a in range(w,3*mod,mod):
                    if a%3==1 and admissible(k,x,a,n,data):
                        nxt[k].add((x,a))
    data = nxt
    actual = tuple(map(len,data.values()))
    assert actual == expected
    print("Precision",3**n,"levels 3 to 5",actual)

# Use the original upper digit sign, conjugating phases by reflection.
for K,layers,total in [(16,13,966),(32,8,128),(64,6,77),(128,6,153),(256,6,144)]:
    t = 3 if K==16 else (K-4)//3
    active = {tuple(range(t))}
    used = 0
    for _ in range(layers):
        used += len(active)
        raw = {standard([v//3 for x in xs for i,j in itertools.product(range(2),repeat=2)
                         for v in [2*x+j-K*i+b] if v%3==0])
               for xs in active for b in range(3)}
        active = {v for v in raw if not covered(v,K//2)}
    assert not active and used==total
    print("Multiplier",K,"input sets",used)

sums = {sum(b*2**(5-j)*3**j for j,b in enumerate(bits))
        for bits in itertools.product(range(2),repeat=6)}
mid = sorted(x for x in sums if 140<=x<=525)
assert (mid[0],mid[-1],len(mid),max(b-a for a,b in zip(mid,mid[1:])))==(140,525,48,19)
print("Six digits, central sums and maximum gap", len(mid), 19)
