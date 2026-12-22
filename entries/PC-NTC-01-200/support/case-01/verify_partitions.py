"""Compare exact partition enumeration, Newton identities and the A398920 inequality."""
from itertools import accumulate
from math import comb
import json


def direct_counts(limit, sizes):
    """Adjoin each allowable size with zero or a positive number of copies."""
    ways = [[0] * (limit + 1) for _ in range(sizes + 1)]
    ways[0][0] = 1
    for size in range(1, limit + 1):
        for k in range(sizes, 0, -1):
            added = [0] * (limit + 1)
            for n in range(size, limit + 1):
                added[n] = ways[k-1][n-size] + added[n-size]
                ways[k][n] += added[n]
    return ways


def newton_counts(limit, sizes):
    power_sums = [[0] * (limit+1) for _ in range(sizes+1)]
    for size in range(1, limit+1):
        for multiplicity in range(1, limit // size+1):
            for j in range(1, min(sizes, multiplicity)+1):
                power_sums[j][multiplicity*size] += comb(multiplicity-1, j-1)
    coeffs = [[0] * (limit+1) for _ in range(sizes+1)]
    coeffs[0][0] = 1
    for k in range(1, sizes+1):
        for n in range(limit+1):
            full = sum((-1)**(j-1) * sum(power_sums[j][u]*coeffs[k-j][n-u]
                       for u in range(1, n+1)) for j in range(1, k+1))
            assert full % k == 0
            coeffs[k][n] = full//k
    return coeffs


def quadruples(n):
    total = 0
    for b in range(1, n):
        for c in range(1, n//b+1):
            remaining = n-b*c
            for a in range(1, (remaining-c)//b+1):
                total += (remaining-a*b)//c
    return total


def divisor_pair_counts(limit):
    tau, sigma = [0]*(limit+1), [0]*(limit+1)
    for d in range(1, limit+1):
        for n in range(d, limit+1, d):
            tau[n] += 1
            sigma[n] += d
    prefix = list(accumulate(tau))
    return [(sum(tau[u]*prefix[n-u] for u in range(1,n))
             - sum(sigma[1:n+1]) + prefix[n])//2 for n in range(limit+1)]


def main():
    limit, sizes = 150, 7
    ways = direct_counts(limit, sizes)
    assert ways == newton_counts(limit, sizes)
    counts = list(accumulate(ways[2]))
    assert counts == divisor_pair_counts(limit)
    assert [quadruples(n) for n in range(51)] == counts[:51]
    archive = [0,0,1,3,8,14,25,38,55,77,104,133,170,214,258,313,372,440,511,592,
               674,776,873,985,1094,1230,1356,1505,1646,1814,1971,2159,2335,2547,
               2729,2960,3167,3421,3651,3917,4158,4458,4717,5036,5319,5663,5958,
               6331,6642,7028]
    assert counts[1:51] == archive
    print(json.dumps({'max_n':limit, 'max_distinct_sizes':sizes,
                      'newton_equalities':(sizes+1)*(limit+1),
                      'divisor_sum_equalities':len(counts), 'quadruple_counts':51,
                      'oeis_terms_matched':len(archive),
                      'A_k_at_150':[sum(row) for row in ways[1:]]},indent=2))


if __name__=='__main__':
    main()
