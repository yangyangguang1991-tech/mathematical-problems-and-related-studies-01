"""Exact finite transcription checks; the asymptotic proof is in the report.
Run with Python 3, no third-party dependencies. Writes a JSON result beside this file.
"""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import json

N = 30
b = [Fraction(0) for _ in range(N + 1)]
b[0] = Fraction(1)
for j in range(1, N + 1):
    for n in range(N, j - 1, -1):
        b[n] += b[n - j] / j
c = [b[n] * factorial(n) for n in range(N + 1)]
assert all(x.denominator == 1 for x in c)
c = [int(x) for x in c]

# Independently count by the component containing label 1.
tri = [[0] * (N + 1) for _ in range(N + 1)]
tri[0][0] = 1
for n in range(1, N + 1):
    for k in range(1, n + 1):
        tri[n][k] = sum(comb(n - 1, j - 1) * c[j] * tri[n - j][k - 1]
                        for j in range(1, n + 1))

# Compare with coefficients of exp(B), and its derivative in the marker.
f = [Fraction(0) for _ in range(N + 1)]
f[0] = Fraction(1)
for n in range(1, N + 1):
    f[n] = sum(j * b[j] * f[n - j] for j in range(1, n + 1)) / n
    assert f[n] * factorial(n) == sum(tri[n])
    assert sum(b[j] * f[n - j] for j in range(1, n + 1)) * factorial(n) == sum(k * tri[n][k] for k in range(n + 1))

# The comparison values are transcribed from the cited OEIS entries.
oeis_triangle = [1,0,1,0,1,1,0,5,3,1,0,14,23,6,1,0,74,120,65,10,1,0,474,904,525,145,15,1,0,3114,7322,5299,1645,280,21,1,0,24240,65764,55244,21329,4200,490,28,1,0,219456,659880,630944,279720,67809,9324,798,36,1,0,2231280,7237296,7782720,3925340,1091265,182973,18690,1230,45,1]
oeis_row_sums = [1,1,2,9,44,270,2064,17682,171296,1867968,22470840,294493320,4195969392,64416698112,1059685905264,18609306423120,347179119075840,6855335163907200,142889687354283264,3133647091691585280,72124075333003155840,1738384773846440146560]
flat = [tri[n][k] for n in range(11) for k in range(n + 1)]
assert flat == oeis_triangle
assert [sum(tri[n]) for n in range(len(oeis_row_sums))] == oeis_row_sums
result = {
    'arithmetic': 'exact Python integers and fractions',
    'egf_vs_labelled_component_recurrence_checks': N,
    'first_moment_checks': N,
    'oeis_triangle_entries_checked': len(oeis_triangle),
    'oeis_row_sum_entries_checked': len(oeis_row_sums),
    'mean_at_n_10': str(Fraction(sum(k * tri[10][k] for k in range(11)), sum(tri[10]))),
    'proof_scope': 'These are finite checks only. The complete asymptotic argument is analytic, not inferred from these checks.'
}
Path(__file__).with_name('nested_cycles_exact_checks.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
