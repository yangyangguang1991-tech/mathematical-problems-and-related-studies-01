# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [marked_profile.py](support/set-01/marked_profile.py)
- [profile.py](support/set-01/profile.py)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B marked_profile.py even
python -X utf8 -B profile.py mass even 3 1
~~~

## Set 02

- [spectrum.py](support/set-02/spectrum.py)
- [verification.json](support/set-02/verification.json)
- [verify.py](support/set-02/verify.py)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-02
python -X utf8 -B spectrum.py --trace 20
python -X utf8 -B verify.py
~~~
