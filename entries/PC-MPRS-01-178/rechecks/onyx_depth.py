"""Offline verification of the pointwise onyx-depth formula in Section 2A.

Usage: python -B rechecks/onyx_depth.py [--count 100000] [--bfs 1000]
All checks use exact integer arithmetic. Standard library only. JSON to stdout.
"""
import argparse
import collections
import hashlib
import json
from fractions import Fraction


def require(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


def up(x):
    return (3*x + 1) // 2


def reference_prefix(stop):
    """Unbounded directed-graph BFS, stopping at the last requested first visit."""
    dist = {1: 0}
    queue = collections.deque([1])
    pending = stop - 1
    while pending:
        x = queue.popleft()
        for y in (up(x), x // 2):
            if y and y not in dist:
                dist[y] = dist[x] + 1
                queue.append(y)
                if y <= stop:
                    pending -= 1
    return [0] + [dist[i] for i in range(1, stop + 1)], len(dist)


def white_back(x):
    require(x % 3 != 1, "not white", x)
    y = (2*x) // 3
    require(up(y) == x, "white inverse", x)
    return y


def distance_table(limit, base):
    """Increasing-index computation, taking a minimum without Ruget's winner test."""
    h = [0] * (limit + 1)
    for x in range(2, limit + 1):
        if x % 3 != 1:
            h[x] = 1 + h[white_back(x)]
        elif x == 4:
            h[x] = base[4]
        else:
            lo = white_back(2*x)
            hi = white_back(2*x + 1)
            require(hi == lo + 1, "split", x)
            prev = [white_back(z) for z in (lo, hi) if z % 3 != 1]
            require(prev and 1 <= min(prev) <= max(prev) < x, "rank", x)
            h[x] = 3 + min(h[z] for z in prev)
    return h


def seed(x):
    q = 0
    while x % 3 != 1:
        x = white_back(x)
        q += 1
    return x, q


def original_algorithm(x):
    """Ruget section 3.4, augmented with the number of black descents."""
    h = d = 0
    while x > 1:
        if x % 3 != 1:
            x = 2*x // 3
            h += 1
        else:
            d += 1
            x = (4*x + 2) // 3
            h += 2
            while x % 3 == 0:
                x = 2*x // 3
                h += 1
            if x % 3 == 1:
                x -= 1
    return h, d


def exceptional_table():
    """Finite certificate for the reverse rounding theorem, including all long edges."""
    cutoffs = {1: 9, 4: 5, 7: 4, 10: 4, 13: 4, 22: 4, 25: 3, 28: 4, 37: 4}
    table = []
    visited = {1}
    for y, k in cutoffs.items():
        H, d = original_algorithm(y)
        M = Fraction(3**H, 2**H * 3**d)
        require(y == 1 or (3*M <= 2*y and y+1 < 2*M), "exception", y)
        W, small, rejected = y, [], []
        for q in range(1, k+1):
            W = up(W)
            x = W // 2
            if q == k or q < 2 or x <= y or x % 3 != 1:
                continue
            other = 4*x+1-W
            if seed(other)[1] > q:
                rejected.append([q, x])
                continue
            require(seed(other)[1] < q and x in cutoffs, "new exception", y, q)
            require(original_algorithm(x) == (H+q+1, d+1), "exception edge", y, q)
            small.append([q, x])
            visited.add(x)
        scaled = M * Fraction(3, 2)**k
        require(2*(W-3) >= 3*scaled and W+4 < 2*scaled, "cutoff", y)
        table.append([y, H, d, k, W, small, rejected])
    require(visited == set(cutoffs), "exception coverage")
    return table


def verify(count, bfs):
    last = 3*count - 2
    limit = max(bfs, 2*last + 1)
    base, bfs_nodes = reference_prefix(bfs)
    h = distance_table(limit, base)
    require(h[:bfs+1] == base, "unbounded BFS disagreement")
    depth = [0] * (count + 1)
    edges = collections.Counter()
    rows = hashlib.sha256()
    first = []
    min_r = max_r = None
    ties = losses = short_edges = 0
    for m in range(1, count + 1):
        x = 3*m - 2
        H = h[x]
        parent, q = 0, 0
        if m > 1:
            odd, e = 2*m - 1, 0
            while odd % 3 == 0:
                odd //= 3
                e += 1
            flag = (2**(e+1) * odd) % 3
            require(flag in (1, 2), "winner residue", m)
            w = 2*x + flag - 1
            other = 4*x + 1 - w
            y, q = seed(w)
            losing_seed, losing_q = seed(other)
            require(q > losing_q == e + 1 and y < losing_seed, "seeds", m)
            require(h[w] == h[y] + q and h[other] == h[losing_seed] + losing_q,
                    "seed heights", m)
            require(H == 1 + min(h[2*x], h[2*x+1]) == 1 + h[w],
                    "distance recurrence", m)
            require(max(h[x-1], h[x+1]) <= H, "black neighbors", m)
            if h[w] == h[other]:
                ties += 1
            else:
                losses += 1
            parent = (y+2)//3
            require(1 <= parent < m and 9*parent <= 8*m+1, "parent", m)
            depth[m] = depth[parent] + 1
            edges[q] += 1
            if q == 2:
                short_edges += 1
                require((y % 8, x % 9) in ((1, 1), (6, 7)), "short edge", m)
            r_num, r_den = 3**q, 2**(q+1)
            require((x-1)*r_den >= (y-1)*r_num and
                    (x+2)*r_den <= (y+2)*r_num, "one edge inequalities", m)
        d = depth[m]
        require(original_algorithm(x) == (H, d), "section 3.4", m)
        num, den = 3**H, 2**H * 3**d
        require(num <= x*den < 3*num, "ceiling identity", m)
        if m > 1:
            require(32*num <= 27*(x-1)*den and 27*(x+2)*den <= 64*num,
                    "shifted bounds", m)
            r = Fraction(x*den, num)
            if min_r is None or r < min_r[0]:
                min_r = (r, m)
            if max_r is None or r > max_r[0]:
                max_r = (r, m)
        row = [m, x, parent, q, H, d]
        rows.update((",".join(map(str, row)) + "\n").encode("ascii"))
        if m <= 11:
            first.append(row)
    # Every white bead belongs to the up-chain of one preceding black bead.
    prior_d = 0
    for x in range(1, last + 1):
        y, q = seed(x)
        d = depth[(y+2)//3]
        H = h[x]
        require(H == h[y] + q, "white extension height", x)
        num, den = 3**H, 2**H * 3**d
        require(num <= x*den < 3*num, "white extension ceiling", x)
        if x not in (1, 2, 3, 5):
            require(3*num <= 2*x*den < 4*num, "reverse rounding", x)
        if x >= 4:
            require((H == h[x-1]) == (d == prior_d), "streak equivalence", x)
        prior_d = d
    return {
        "exception_fields": ["y", "h", "d", "K", "U^K(y)", "short_edges", "nonwinners"],
        "exception_certificate": exceptional_table(),
        "result": "PASS",
        "onyxes": count,
        "beads_through": last,
        "distance_table_through": limit,
        "infinite_graph_bfs_prefix": bfs,
        "bfs_nodes_seen": bfs_nodes,
        "height_ties": ties,
        "strict_wins": losses,
        "two_up_edges": short_edges,
        "edges_by_number_of_up_steps": dict(sorted(edges.items())),
        "max_depth": max(depth),
        "first_onyx_at_max_depth": depth.index(max(depth), 1),
        "min_x_over_M_nonroot": [str(min_r[0]), min_r[1]],
        "max_x_over_M_nonroot": [str(max_r[0]), max_r[1]],
        "fields": ["m", "x", "parent_or_0", "up_steps", "h", "depth"],
        "first_rows": first,
        "csv_no_header_LF_sha256": rows.hexdigest()
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--count", type=int, default=100000)
    p.add_argument("--bfs", type=int, default=1000)
    args = p.parse_args()
    if args.count < 2 or args.bfs < 4:
        p.error("require --count >= 2 and --bfs >= 4")
    print(json.dumps(verify(args.count, args.bfs), ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()

