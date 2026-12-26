"""Finite rational checks for the independent proof of Daly (3.6). No packages."""
from fractions import Fraction as F
from math import factorial
import json


def check():
    a, c_upper = F(7, 10), F(9, 16)
    # gamma > H_8 - log(8) - 1/16 by the trapezoid rule for 1/x.
    lower = sum(F(1, j) for j in range(1, 9)) - F(1, 16)
    exp_lower = sum(lower**j / factorial(j) for j in range(10))
    assert exp_lower > F(8, 1) / c_upper
    # 3/(4e) < 3/10 by e > 1+1+1/2.
    large_n = a - c_upper * a**2 / 2 - F(1, 17)
    assert large_n > F(1, 2)
    values = {}
    for n in range(1, 17):
        # Truncate n E[z**T_n] to degree n. b[0] is zero.
        b = [F(0) for _ in range(n + 1)]
        b[1] = F(1)
        for i in range(2, n + 1):
            for j in range(n, i - 1, -1):
                b[j] += b[j - i] / (i - 1)
        # E[min(Q,a)] = a - 4n int_0^a (a-t) C(t) dt.
        # The expression below bounds it from below by dropping the factor
        # 0 <= a-t <= 1 in the subtracted integral, then using c <= 9/16.
        bound = a - 2 * n * c_upper * a**3 / 3
        bound += 2 * sum(b[j] * max(a - F(j, n), 0)**2 for j in range(1, n + 1))
        values[n] = bound
        assert bound > F(1, 2)
    assert min(values.values()) == values[2] == F(2091, 4000)
    return {
        "threshold": str(a),
        "upper_bound_exp_minus_gamma": str(c_upper),
        "lower_bound_exp_H8_minus_1_over_16": str(exp_lower),
        "n_ge_17_lower_bound": str(large_n),
        "n_le_16_lower_bounds": {str(n): str(v) for n, v in values.items()},
        "minimum_small_n": str(values[2]),
        "all_strictly_above_half": True,
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
