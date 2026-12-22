"""Check the cover for exactly four distinct prime factors."""

from itertools import chain
from math import isqrt
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Enable Python assertions.")


def factors(n):
    assert n>=1
    p=2
    while p*p<=n:
        while n%p==0:
            n//=p
            yield p
        p+=1
    if n>1:
        yield n


def squareclass(s):
    odd=set()
    for p in chain(factors(s-2),factors(s+2)):
        odd.symmetric_difference_update((p,))
    assert odd
    return odd


def check_labels(edges,order,r):
    if r==1:
        # The XOR of an odd number of ones cannot vanish.
        acc=set()
        for x in edges:
            acc^=x
        assert len(edges)%2==1 and not acc
        return 0
    assert len(set(order))==len(order)
    # Use a basis of the columns of the edge incidence matrix.  Every
    # labeling has an equivalent one vanishing on all nonbasis columns.
    assert set.union(*edges)<=set(order)
    pivots={}
    basis=[]
    for p in reversed(order):
        mask=sum(1<<i for i,e in enumerate(edges) if p in e)
        while mask and mask.bit_length() in pivots:
            mask^=pivots[mask.bit_length()]
        if mask:
            pivots[mask.bit_length()]=mask
            basis.append(p)
    basis.reverse()
    rows=[[] for _ in basis]
    for e in edges:
        support=[i for i,p in enumerate(basis) if p in e]
        assert support
        rows[support[-1]].append(support[:-1])
    labels=[]
    calls=0

    def reject(i,dim):
        nonlocal calls
        calls+=1
        assert i<len(basis),"unblocked assignment"
        forbidden=set()
        for indices in rows[i]:
            v=0
            for j in indices:
                v^=labels[j]
            forbidden.add(v)
        # The span already used is the first 2**dim vectors.  The
        # pointwise stabilizer acts transitively on vectors outside it.
        for x in range((1<<dim)+int(dim<r)):
            if x not in forbidden:
                labels.append(x)
                reject(i+1,dim+int(x==1<<dim))
                labels.pop()

    reject(0,0)
    return calls


def check_dyadic(h,s):
    if not h:
        return
    assert s%2==0
    d=(s//2)**2-1
    if h==7:
        while d%4==0:
            d//=4
        assert d%8==1
    else:
        assert any((z*z-d)%2**(h+1)==0 for z in range(2**(h+1)))


def main():
    tree=json.loads(Path(__file__).with_name("tree43.json").read_text(encoding="ascii"))
    assert not tree["failed"]
    data=tree["records"]
    nodes={(e["h"],tuple(e["P"])):e for e in data}
    seen=set()
    assert len(nodes)==len(data)
    terminals=set()
    visits=0

    def visit(h,P):
        nonlocal visits
        if (h,P) in seen:
            return
        seen.add((h,P))
        node=nodes[h,P]
        r=4-len(P)-bool(h)
        assert 1<=r<=4 and list(P)==sorted(set(P))
        assert all(list(factors(p))==[p] and 3<=p<=379 for p in P)
        assert node["s"]==sorted(set(node["s"]))
        edges=[]
        for s in node["s"]:
            assert 3<=s<=2192830
            check_dyadic(h,s)
            e=squareclass(s)
            assert max(e)<=379
            for p in P:
                d=1
                for v in e:
                    d=d*v%p
                assert pow(d,(p-1)//2,p)==1
            edges.append(e)
        visits+=check_labels(edges,node["order"],r)
        for p in set.union(*edges)-{2}:
            Q=tuple(sorted((*P,p)))
            if r==1:
                terminals.add((h,Q))
            else:
                visit(h,Q)

    for h in (0,1,3,5,7):
        visit(h,())
    assert set(nodes)==seen
    print("Nodes, traces and maximum",len(nodes),sum(len(z["s"]) for z in data),
          max(max(z["s"]) for z in data))
    print("Label search visits and terminal supports",visits,len(terminals))


if __name__=="__main__":
    main()
