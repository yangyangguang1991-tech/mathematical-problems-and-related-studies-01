# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [distinct.py](support/set-01/distinct.py)
- [rank.json](support/set-01/rank.json)
- [rank.py](support/set-01/rank.py)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B distinct.py
python -X utf8 -B rank.py
~~~

## Earlier monotonicity theorem

[Bibliographic record](support/prior/source.json) · [Integer enclosure](support/prior/reproduce_he.py) · [Expected output](support/prior/expected.txt)

The [program](support/prior/reproduce_he.py) recomputes the finite comparison through degree 5,000 and checks rational constants in the tail bounds. All inputs are explicit in the program. The paper proves its estimate for the tail separately.

~~~sh
cd support/prior
python -X utf8 -B reproduce_he.py
~~~
