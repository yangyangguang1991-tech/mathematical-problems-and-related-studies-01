"""Certificate for the minimum absolute CRT representative for 28 local rows.
Uses only Python integers, the standard library and a heap of at most 6500 nodes.
Run after check-local.py.  The previously tabulated rows are its verified output.
"""
from heapq import heapify, heapreplace, heappop
from math import prod
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parent
EXPECTED = 1086640441159600817402774859283987012158489478435418153434623874388075575045075046036382770756398269877620927422103630687807460104814220903318706086404

def verify(ok, what):
    if not ok:
        raise ArithmeticError(what)

def balanced(parts):
    groups, sizes = [[], []], [1, 1]
    for row in sorted(parts, key=len, reverse=True):
        j = int(sizes[0] > sizes[1])
        groups[j].append(row)
        sizes[j] *= len(row)
    return groups

def partial(rows, M):
    out = [0]
    for row in rows:
        out = [(a+b) % M for a in out for b in row]
    return sorted(out)

def pushes(rows, M, color):
    """Produce sorted cyclic shifts using the last wrapped index as pivot."""
    from bisect import bisect_left
    U, V = (partial(g, M) for g in balanced(rows))
    if len(U) > len(V):
        U, V = V, U
    print("Quarter sizes", color, len(U), len(V), flush=True)
    for x in U:
        j = bisect_left(V, M-x) % len(V)
        yield ((x+V[j]) % M, color, x, j, len(V), V)

def closest(left, right, M):
    # Each row contains all cyclic sums x + V[j], starting from the smallest.
    heap = list(pushes(left,M,0)) + list(pushes(right,M,1))
    print("Initial heap entries", len(heap), flush=True)
    verify(len(heap)<=6500, "heap size")
    heapify(heap)
    old = first = None
    seen = [0,0]
    best, wins = M, 0
    while heap:
        t, color, x, j, length, V = heap[0]
        seen[color] += 1
        if old is None:
            first = t, color
        else:
            if old >= t:
                raise ArithmeticError("sums not strictly increasing")
            if color != last:
                gap = t-old
                if gap < best:
                    best, wins = gap, 1
                elif gap == best:
                    wins += 1
        old, last = t, color
        if length == 1:
            heappop(heap)
        else:
            j += 1
            if j == len(V):
                j = 0
            s = x+V[j]
            if s >= M:
                s -= M
            heapreplace(heap, (s, color, x, j, length-1, V))
    if first[1] != last:
        gap = M-old+first[0]
        if gap < best:
            best, wins = gap, 1
        elif gap == best:
            wins += 1
    return best, wins, seen

def main():
    table = {int(k):v for k,v in json.loads((BASE/"local.json").read_text()).items()}
    witness = json.loads((BASE.parent/"transition"/"witness.json").read_text(encoding="utf-8"))
    N, y0 = int(witness["N"]), int(witness["y"])
    M = prod(table)
    verify(len(table)==28 and N%M==0, "selected modulus")
    sizes = [len(v) for v in table.values()]
    verify(prod(sizes)==200385994162176 and sum(sizes)==122, "table dimensions")
    blocks = []
    for p, row in table.items():
        verify(set(row)=={-r%p for r in row} and 0 not in row and y0%p in row,"symmetry")
        e = M//p
        inv = pow(e,-1,p)
        blocks.append([e*(x*inv%p) for x in row])
    L,R = balanced(blocks)
    # Quotient by global sign, fixing a nonzero pair on the larger side.
    anchor = next(row for row in L if len(row)==2)
    anchor.pop()
    counts = [prod(map(len, rows)) for rows in [L,R]]
    verify(2*prod(counts)==prod(sizes), "coverage")
    print("M", M)
    print("CRT choices with both signs",prod(sizes))
    best, wins, seen = closest(L,R,M)
    verify(seen==counts, "merge sizes")
    verify(wins==1 and best==EXPECTED and best>10**150, "exact minimum")
    verify(all(best%p in row for p,row in table.items()), "minimum is attained locally")
    verify(best**2>N and best<N//2 and best<y0<N, "bounds")
    print("Merge sizes", seen)
    print("Minimum absolute representative for the 28 rows", best)
    print("Minimizers up to simultaneous sign", wins)
    print("Every full witness has least absolute residue > 10^150.")

if __name__=="__main__":
    main()
