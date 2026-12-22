"""Exact certificates for adjacent starting values. Python 3.11+."""
from argparse import ArgumentParser
from functools import cache
from balanced import trace, order
from pathlib import Path

def witness(q,x,n):
    if not 0<=x<2**n:
        raise ValueError("invalid representative")
    row=trace(q,x,n)
    if row is None or row[0]!=n:
        raise ArithmeticError((q,x,n))
    _,y,a,b=row
    if a[-1]==b[-1] or abs(a[-1]-b[-1])%order(q):
        raise ArithmeticError(q)
    return q,n,x,y,len(a)

def reverse_classes(q, limit):
    """All first balanced classes through limit, represented at common length."""
    powers = [1 << t for t in range(limit)]
    period = order(q)
    # Buckets are sorted by the second index so that j >= b ends a scan.
    bucket = [[] for _ in range(q)]
    for j, y in enumerate(powers):
        for i, x in enumerate(powers):
            bucket[(y-x) % q].append((i, j, x-y))

    # If h=min(a,b), at most h pairs remain. Include the final
    # common shift in the bound on each possible sign of the value.
    bound = [[0]*limit for _ in range(limit)]
    for a in range(limit):
        for b in range(limit):
            h = min(a,b)
            bound[a][b] = q**h + ((q**h << (b-h))-powers[b])//(q-2)

    @cache
    def choices(a,b,residue):
        return tuple((i,j,c) for i,j,c in bucket[residue] if i<a and j<b)

    hits = []
    a_path, b_path = [], []
    def visit(a, b, value):
        if value > bound[a][b] or -value > bound[b][a]:
            return
        a_path.append(a)
        b_path.append(b)
        d = min(a,b)
        if a != b and abs(value) == powers[d]:
            A, B = (a_path, b_path) if value > 0 else (b_path, a_path)
            left = tuple(i-d for i in reversed(A))
            right = tuple(j-d for j in reversed(B))
            n = limit-d
            inverse = pow(q, -1, 1 << n)
            root = -sum((inverse**i) << s for i,s in enumerate(left,1)) % (1 << n)
            row = trace(q,root,n)
            if not row or row[0] != n or tuple(row[2]) != left or tuple(row[3]) != right:
                raise ArithmeticError((q, n, root))
            hits.append((n, root, row[1], len(left)))
        if d:
            for i,j,delta in choices(a,b,value % q):
                visit(i, j, (value+delta)//q)
        a_path.pop()
        b_path.pop()

    for gap in range(period, limit, period):
        a, b = limit-1, limit-1-gap
        visit(a, b, (powers[a]-powers[b])//q)
    if len(hits) != len(set(hits)):
        raise ArithmeticError("duplicate first class")
    choices.cache_clear()
    return sorted(hits)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--first", action="store_true",
                        help="also exclude all earlier times by backward enumeration")
    args = parser.parse_args()
    rows = []
    for line in Path(__file__).with_name("adjacent.txt").read_text(encoding="ascii").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        q,n,x,y,k = map(int,line.split())
        if witness(q,x,n) != (q,n,x,y,k):
            raise ArithmeticError(q)
        rows.append((q,n,x,y,k))
    if [v[0] for v in rows] != list(range(3,100,2)):
        raise ArithmeticError("missing or unordered multiplier")
    print("Adjacent witnesses verified for all 49 odd multipliers from 3 to 99.", flush=True)
    if args.first:
        for q,n,x,y,k in rows:
            hits = reverse_classes(q,n)
            if (n,x,y,k) not in hits or hits[0][0] != n:
                raise ArithmeticError((q,n,hits))
            print(q, n, len(hits), flush=True)
        print("All 49 minimum times verified. Columns give q, time and number of first classes.")


if __name__ == "__main__":
    main()
