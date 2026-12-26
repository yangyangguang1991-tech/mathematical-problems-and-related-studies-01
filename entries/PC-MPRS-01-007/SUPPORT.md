# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [cubic.cjs](support/set-01/cubic.cjs)
- [examples.cjs](support/set-01/examples.cjs)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
node cubic.cjs
node examples.cjs --quick
~~~

The listed example run omits the two largest extension degrees. Omit the quick option for the longer check. The cubic calculation is separate.

## Set 02

- [prime_roots.json](support/set-02/prime_roots.json)
- [prime_roots.py](support/set-02/prime_roots.py)
- [uniform.json](support/set-02/uniform.json)
- [uniform.py](support/set-02/uniform.py)
- [witness.json](support/set-02/witness.json)
- [witness.py](support/set-02/witness.py)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-02
python -X utf8 -B prime_roots.py
python -X utf8 -B uniform.py
python -X utf8 -B witness.py
~~~

## Set 03

- [modular.py](support/set-03/modular.py)
- [modular_certificate.json](support/set-03/modular_certificate.json)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-03
python -X utf8 -B modular.py
~~~
