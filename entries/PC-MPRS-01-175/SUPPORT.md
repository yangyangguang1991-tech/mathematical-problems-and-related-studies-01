# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [base.py](support/set-01/base.py)
- [certificate.json](support/set-01/certificate.json)
- [independent.py](support/set-01/independent.py)
- [mx150_triangle.py](support/set-01/mx150_triangle.py)
- [rules.json](support/set-01/rules.json)
- [sieve.py](support/set-01/sieve.py)
- [full.py](support/set-01/full.py) · full certificate comparison

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B base.py
python -X utf8 -B independent.py
python -X utf8 -B mx150_triangle.py
python -X utf8 -B sieve.py 11
~~~

The command above tests a single modulus. To compare every stage of every listed modulus, run the following from the entry directory. This can require considerable memory and time.

~~~sh
cd support/set-01
python -B full.py
~~~
