"""Check the rank-one Quickselect law by the independent pivot recurrence."""
from math import factorial
from collections import Counter


def main():
    laws = [Counter({0: 1})]
    ntrials = 0
    for n in range(1, 91):
        # The rank of the first pivot is uniform. Retain the lower subproblem.
        c = Counter()
        for lower in range(n):
            factor = factorial(n-1)//factorial(lower)
            for m, count in laws[lower].items():
                c[m+n-1] += factor*count
        assert sum(c.values()) == factorial(n)
        laws.append(c)
        # Separately multiply the weighted Bernoulli factors.
        coeff = Counter({n-1: 1})
        for j in range(1, n):
            nxt = Counter()
            for m, a in coeff.items():
                nxt[m] += j*a
                nxt[m+j-1] += a
            coeff = nxt
        assert coeff == c
        ntrials += len(c)
    print("input sizes", len(laws)-1, "distinct counts compared", ntrials)


if __name__ == "__main__":
    main()
