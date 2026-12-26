# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [candidates-input.json](support/set-01/candidates-input.json)
- [exact_three.json](support/set-01/exact_three.json)
- [odd_arithmetic.py](support/set-01/odd_arithmetic.py)
- [power_candidates.json](support/set-01/power_candidates.json)
- [short_three.json](support/set-01/short_three.json)
- [verify_exact_three.py](support/set-01/verify_exact_three.py)
- [verify_power_candidates.py](support/set-01/verify_power_candidates.py)
- [verify_powers.py](support/set-01/verify_powers.py)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B odd_arithmetic.py
python -X utf8 -B verify_exact_three.py
python -X utf8 -B verify_power_candidates.py
python -X utf8 -B verify_powers.py 1000
~~~

The supplied candidate list is an input. Checking it does not repeat the search that produced it.
