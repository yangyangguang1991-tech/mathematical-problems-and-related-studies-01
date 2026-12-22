# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [check_connections.py](support/set-01/check_connections.py)
- [prefixes.json](support/set-01/prefixes.json)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B check_connections.py
~~~

The prefix file records sample lengths, [OEIS](https://oeis.org/) links and SHA-256 values of comma-separated decimal terms. The program derives its own coefficients and digits before comparing their fingerprints.
