# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [local_receipt.json](support/set-01/local_receipt.json)
- [verify_local.py](support/set-01/verify_local.py)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B verify_local.py
~~~

## Finite tests

- [Finite coordinate sumsets](support/case-01/verify_sumsets.py)

From the entry directory run the following command with Python 3.11 or later. The programs use temporary copies. 

~~~sh
python -B run_support.py
~~~
