# Proposed correction to OEIS A185358

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-238](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-238) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The following formulas concern the least starting index in [A185358](https://oeis.org/A185358).

## Definition

Let $a(m)$ be the least positive $r$ for which $n^n\bmod m$, indexed by $n\ge 1$, is periodic for all $n\ge r$. Specifying “least” makes the starting point unique. The eventual period length is A174824.

## Data and formula

In the displayed list of revision 30, the entries at 32 and 64 are both 5. The least starting index is 3 in each case. Across all 5,000 terms, the formula in that revision agrees with the published table. The least-index formula below changes 124 terms. It replaces 5 by 3 in 116 rows, 9 by 7 in seven rows, and 5 by 4 at $2592=32\cdot81$.

For each exact prime power $p^e\parallel m$ put $j=\lfloor(e-1)/p\rfloor$. The contribution $L(p,e)$ is $p(j-1)$ if $j>0$ and $p\mid j$, and $pj$ otherwise. Then $a(1)=1$ and for $m>1$

$$
a(m)=1+\max_{p^e\parallel m} L(p,e).
$$

## Proof

Let $T$ be the least common multiple of $m$ and all $p-1$ with $p\mid m$. For each $p^e\parallel m$, both $p^e$ and $\varphi(p^e)=p^{e-1}(p-1)$ divide $T$. The argument needs only a common period of the tail. For any positive multiple $D$ of $T$, the difference between the terms at $n+D$ and $n$ is congruent to $n^n(n^D-1)$ modulo $m$. This vanishes modulo $p^e$ when $p\nmid n$, by Euler's theorem. When $p\mid n$ it vanishes exactly when $n v_p(n)\ge e$. This uses the pointwise criterion in Grau and Oller-Marcén, Proposition 1.

A failure at $p^e$ requires a positive multiple of $p$ smaller than $e$, so the largest candidate is $pj$. If $j=0$ there are no such multiples. If $p\nmid j$, the candidate fails. If $j>0$ and $p\mid j$, then $pj\,v_p(pj)\ge 2pj\ge pj+p\ge e$. The preceding multiple $p(j-1)$ fails because its valuation is exactly one. This proves the formula and rules out an earlier start for any period. Indeed, an earlier period could also be multiplied by $T$.

For the first discrepancy, $2^2\equiv4\pmod {32}$, while every even $n\ge4$ gives zero modulo 32. The odd terms agree after a shift of 32. Hence $a(32)=3$. The condition $a(m)>1$ remains equivalent to $p^{p+1}\mid m$ for some prime $p$, as in A185359.

## Computing the least starting index

~~~python
def a(m):
    if m < 1:
        raise ValueError("The modulus must be positive")
    p, last = 2, 0
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e:
            j = (e - 1) // p
            if j and j % p == 0:
                j -= 1
            last = max(last, p * j)
        p = 3 if p == 2 else p + 2
    # A remaining prime has exponent one and contributes zero.
    return last + 1
~~~

The [independent implementation](../rechecks/starts.py) uses only the Python standard library. The Mathematica and Python listings in revision 30 both give a sufficient starting index.

## Sources and credit

R. Hampel, Annales Polonici Mathematici 1, 360–366 (1955). The [archival scan](https://web.archive.org/web/20251011105346id_/http://matwbn.icm.edu.pl/ksiazki/apm/apm1/apm129.pdf#page=3), pp. 364–365, shows the distinction between (14), which gives a sufficient start, and (15), which gives the correct least period. The comparison at (14) loses the factor $1+v_p(k)$ in the valuation of $(kp)^{kp}$. Page 366 applies (14) to all moduli.

José María Grau Ribas introduced A185358 and G. C. Greubel supplied its 5000-term table. The replacement values were calculated from the formula above. The [table](https://oeis.org/A185358/b185358.txt) is credited to G. C. Greubel and the OEIS Foundation Inc. See the [OEIS licensing terms](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement). The companion program can verify the original table and generate the corrected values locally.
