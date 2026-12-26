"""Exact polynomial specializations and direct color marking for the companion note."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json

from verify_thresholds import partitions


def direct_state_sums(n, colors):
    ordinary = [0] * (n + 1)
    below = [0] * (n + 3)
    length = states = 0
    for parts in partitions(n, n):
        counts = Counter(parts)
        for marks in product(range(colors), repeat=len(counts)):
            states += 1
            length += len(parts)
            for (size, mult), color in zip(counts.items(), marks):
                ordinary[size] += mult - (color != 0)
            maximum = max(parts, default=0)
            for k in range(1, n + 3):
                below[k] += sum(counts[j] < k for j in range(1, maximum + 1))
    return states, length, ordinary, below


def run():
    limit = 24
    checks = explicit = weighted_conjugations = 0
    for a in (1, 2, 3, 4, -1, Fraction(1, 2), Fraction(5, 3)):
        distinct_gf = [1] + [0] * limit
        for j in range(1, limit + 1):
            for n in range(limit, j - 1, -1):
                distinct_gf[n] += a * distinct_gf[n - j]
        for n in range(limit + 1):
            ordinary = [0] * (n + 1)
            below = [0] * (n + 3)
            missing, excess = Counter(), Counter()
            length = states = 0
            for parts in partitions(n, n):
                counts = Counter(parts)
                d, high = len(counts), max(parts, default=0)
                weight = a**d
                length += weight*len(parts)
                states += weight
                missing[high - d] += weight
                excess[len(parts) - d] += weight
                for j, mult in counts.items():
                    ordinary[j] += weight*mult - (a-1)*a**(d-1)
                for k in range(1, n + 3):
                    below[k] += weight*(high - sum(mult >= k for mult in counts.values()))
            for k in range(1, n + 3):
                assert below[k] == length - a*sum((1-a)**(j-k)*ordinary[j] for j in range(k,n+1))
                checks += 1
            assert missing == excess and missing[0] == distinct_gf[n]
            weighted_conjugations += 1
            if n <= 12 and a in (1,2,3,4):
                assert direct_state_sums(n, a) == (states, length, ordinary, below)
                explicit += states
    assert direct_state_sums(3,3)[1:] == (30,[0,10,3,1],[0,6,27,27,30,30])
    return {"range_n":[0,limit], "integer_and_rational_weights":7, "threshold_identities":checks,
            "weighted_conjugation_checks":weighted_conjugations, "explicit_colored_states":explicit}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
