"""Lower bound on the real part of K4 reliability, using a circumscribed dodecagon."""
from itertools import combinations, combinations_with_replacement, product

def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def connected(edges):
    seen = {0}
    while True:
        new = seen.union(*(set(e) for e in edges if seen.intersection(e)))
        if new == seen:
            return len(seen) == 4
        seen = new

def main():
    D = 30
    vertices = [(15,4),(11,11),(4,15)]
    for i in range(9):
        x,y = vertices[i]
        vertices.append((-y,x))
    for (x,y),(a,b) in zip(vertices,vertices[1:]+vertices[:1]):
        cross = x*b-a*y
        assert cross > 0 and 4*cross**2 >= D**2*((a-x)**2+(b-y)**2)
        assert all((a-x)*(v-y) >= (b-y)*(u-x) for u,v in vertices)
    edges = list(combinations(range(4),2))
    states = [(i,j) for i in range(8) for j in range(8)
              if connected([e for k,e in enumerate(edges) if (i+8*j) >> k & 1])]
    assert len(states) == 38
    def weights(idx):
        ans = []
        for mask in range(8):
            w = (1,0)
            for k,h in enumerate(idx):
                a,b = vertices[h]
                w = mul(w,(D-a,-b) if mask >> k & 1 else (a,b))
            ans.append(w)
        return ans
    inds = range(12)
    table = {t: weights(t) for t in product(inds, repeat=3)}
    count, best, witness = 0, None, None
    for t in combinations_with_replacement(inds,3):
        a = table[t]
        # Group connected states by the final three edges.
        bins = [[0,0] for _ in range(8)]
        for i,j in states:
            bins[j][0] += a[i][0]
            bins[j][1] += a[i][1]
        for u,b in table.items():
            x = sum(s*c-t0*d for (s,t0),(c,d) in zip(bins,b))
            if best is None or x < best:
                best, witness = x, t+u
            count += 1
    assert (count,best) == (628992,2538726)
    print("assignments", count, "minimum", best, "/", D**6, "indices", witness)

if __name__ == "__main__":
    main()
