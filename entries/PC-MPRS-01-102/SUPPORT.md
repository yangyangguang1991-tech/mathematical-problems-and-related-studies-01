# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Certificate checks

The [constructor](appendix/verify.py) treats prescribed counts on the whole real line. The five-term construction gives even counts. Six or more terms allow either parity. The construction and its hypotheses are given in [PC-MPRS-01-124](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-124), [Prescribing the number of simple real zeros with integer coefficients](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/blob/v1.0.0/entries/PC-MPRS-01-124/papers/support-01.pdf). The [certificate checker](appendix/certificates.py) compares eleven certificates and two exceptional examples, then checks a derivative calculation. These finite tests do not establish a general bound outside the stated hypotheses.

Use Python 3.11 or newer with assertions enabled.

~~~sh
cd appendix
python -B certificates.py
~~~
