# Limiting masses at even and odd traces

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-194](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-194) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Use the notation of the [spectral calculation](spectrum.md). We sample uniformly among positive traces of one parity up to a growing bound. For an odd prime $\ell$, the admissible trace residues are $x+x^{-1}$ with $x$ nonzero modulo $\ell$. Each fiber is an inversion orbit, since the corresponding quadratic has at most two roots and their product is 1. The two fixed points are $1,-1$, so the fraction of admissible residues is

$$
w_\ell=\frac{\ell+1}{2\ell}.
$$

## Why the limiting laws are discrete

For a finite list of odd primes the tests are independent in the limit by the Chinese remainder theorem. They are also independent of the choice between 0 and 2 modulo 4 on the even subsequence. Any specified finite set of prime-power tests has a limiting probability by periodicity, with dependence allowed between powers of the same prime.

The probability that fewer than two of the first $m$ odd primes are admissible is at most $(m+1)2^{-m}$ in the limit, since each success probability is at least one half. With two admissible primes bounded by $B$, the first two moduli are bounded by $B$. The finite rule determines $Y(n)$ by tests of moduli at most $B^2$. Thus the distribution can be approximated in total variation by finite periodic laws with arbitrarily small error. This yields a countably supported probability law for $Y(n)$. The uniform bound $|K(n)/n-Y(n)|\le2/(n+2)$ then gives weak convergence of $K(n)/n$ to that same law.

## Even traces

The first two masses are $\Pr(Y=1/6)=2/3$ and $\Pr(Y=1/4)=1/6$. Indeed the first event requires 3, and the second excludes 3 and requires 4. For an odd prime $p\ge5$ one must exclude 4 and all smaller odd primes and include $p$. Thus

$$
\Pr(Y=1/2-1/p)=\frac{w_p}{2}\prod_{\substack{3\le\ell<p\\\ell\ {\rm prime}}}(1-w_\ell).
$$

## The odd atom at two fifteenths

If 3 and 5 are admissible then 15 is admissible. The three points $1/3,1/5,1/15$ and zero give a largest gap of $2/15$. Its top gap cannot be split because there is no odd integer strictly between 3 and 5.

Conversely the largest gap is attained between two positive reciprocals, since there are infinitely many admissible moduli and zero is an accumulation point. If $1/u-1/v=2/15$ for odd $u<v$, then $u<15/2$ and $v=15u/(15-2u)$. The possibilities are $(3,5),(5,15),(7,105)$. In each case admissibility passes to 3 and 5. The limiting mass is therefore $w_3w_5=2/5$. The [separate equality calculation](exact.md) shows that $K(n)/n$ takes this exact value at only one odd trace.
