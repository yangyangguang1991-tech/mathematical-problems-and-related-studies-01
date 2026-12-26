# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Finite tests

- [Finite coordinate sumsets](support/case-01/verify_sumsets.py)

From the entry directory run the following command with Python 3.11 or later. The programs use temporary copies. 

~~~sh
python -B run_support.py
~~~

## Which computation supports the density bound?

The finite coordinate-sum program tests the higher-dimensional formulas discussed in [entry 197](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-197). It plays no role in the density enclosure. For the two-coordinate calculations use [the local comparison](rechecks/local_ratios.py) and [the density certificate](rechecks/density_certificate.py).
