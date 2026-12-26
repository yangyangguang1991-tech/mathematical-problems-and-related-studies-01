# An optimal stopping bound for binary input

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-170](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-170) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We use the state transitions, the convergence $M_t/t\to\alpha$ in probability and the range conversion of [the binary argument](binary.md), Sections 2 and 3. Only the unconditional part of the binary argument is used.

## Stopping after a variable number of steps

For a Haar-uniform 2-adic input $Y$, use the filtration $\mathcal F_t=\sigma(Y\bmod 2^t)$. Take a stopping time $1\le\tau\le H$. Choose an admissible word attaining $M_\tau$, breaking ties deterministically from the observed bits. On a fixed stopping cylinder, adding $2^\tau z$ to the input adds $3^{\tau-M_\tau}z$ to the output. This multiplier is odd, so the output is Haar-uniform conditionally on every stopping cylinder. Restarting therefore gives independent copies of the pair $(\tau,M_\tau)$. Fit as many whole blocks as possible into a budget $T$ and fill the remaining steps by white singleton moves. Their combined reward is a lower bound for $M_T$. Since the block lengths lie between 1 and $H$, the strong law of large numbers applied to the sums of rewards and lengths, together with $M_T/T\to\alpha$ in probability, gives
$$
    \alpha\ \ge\ \frac{\mathbb E M_\tau}{\mathbb E\tau}.
$$
Taking deterministic times tending to infinity and using $0\le M_t/t\le1$ gives the reverse bound on the supremum. Thus $\alpha$ is the supremum of these ratios over bounded stopping times. Deciding that the next block would exceed the budget can use further bits. This does not affect the pointwise lower bound, since every word actually used depends only on the bits within its cost.

For positive integers $r,s$, define an integer table $B_t$, row index $0\le y<2^t$, decreasing from the upper limit $H$ to $1$.
$$
 \begin{aligned}
 B_H(y)&=sM_H(y)-rH,\\
 B_t(y)&=\max\left\{2^{H-t}(sM_t(y)-rt),\
                      B_{t+1}(y)+B_{t+1}(y+2^t)\right\}.
 \end{aligned}
$$
Since the next bit is fair and independent, $B_t(y)/2^{H-t}$ is the largest conditional expectation of $sM_\tau-r\tau$ among rules stopping between $t$ and $H$. Write $Q=B_1(0)+B_1(1)$. If $Q>0$, use the optimal rule and $\mathbb E\tau\le H$ to obtain
$$
 \alpha\ge r/s+\frac{Q}{2^H sH}>r/s.                                      \tag{1}
$$
## Independent calculation and verification

Put $N_t(y)=M_t(y)$. Let $P_t(y)$ be the largest number of black rounds for a return from a pair to a singleton in $t$ steps, with value $-1$ if this is impossible. Start with $N_0=0$ and $P_0=-1$. Each argument on the right is reduced modulo two raised to the number of remaining steps. The state transitions give
$$
 \begin{aligned}
 N_t(y)&=\max\{N_{t-1}(\lceil3y/2\rceil),P_{t-1}(\lfloor3y/2\rfloor+1)\},\\
 P_t(y)&=\max\{-1,\ P_{t-1}(3y/2)\ [2\mid y],\
                1+N_{t-2}((3y-2)/4)\ [t\ge2,\ y\equiv2\pmod4]\}.
 \end{aligned}
$$
Omit each term whose bracketed condition fails. Only a nonnegative $N$ value is incremented. The [program](../additional/stopping.py) checks $Hs2^H<2^{63}$ for the signed 64-bit score calculation. The count tables use signed bytes, sufficient for $H\le30$ because every count is at most $H$.

| $H$ | $r$ | $s$ | $Q$ |
|---:|---:|---:|---:|
|23|2269818|10000000|43274840|
|28|23149167|100000000|917515124|
|29|232|1000|4166333184|
|30|233|1000|1255928852|

Run the following commands from the additional directory using Python 3.11 or later and NumPy.

~~~text
python -B stopping.py 23 2269818 10000000
python -B stopping.py 28 23149167 100000000
python -B stopping.py 29 232 1000
python -B stopping.py 30 233 1000
~~~

At $H=29$ the frequencies of $M_{29}=0,\ldots,9$ are, in order,
$$
 58,\ 3498,\ 60042,\ 711694,\ 6732998,\ 48697332,\ 213630900,\
 241231460,\ 25606668,\ 196262.
$$
At $H=30$ the frequencies for counts zero through ten are

~~~text
60 3768 66410 807364 7928462 61329436 317425194 566998210 117252554 1929342 1024
~~~

Run the commands sequentially. The program stores all states through height 22. For higher levels it constructs blocks of at most 65,536 entries by recursively evaluating the same two state transitions. A depth-first traversal combines the two continuations for each stopping decision and accumulates the histogram block by block. The first computation alone certifies $\alpha>0.2269818$.

## Numerical consequence

Using the last line and (1)
$$
 \alpha\ge \frac{233}{1000}+\frac{1255928852}{30\cdot1000\cdot2^{30}}
           > 0.23303898.
$$
With $a=\log(3/2)$, $\lambda=\log3$ and $p=2/9$ as in the binary argument, we obtain
$$
 G(\alpha)+p/a=\frac{(11a-2\lambda)\alpha}{9a(a-\lambda\alpha)}>0.9669702.
$$
By monotonicity, first use $\rho=0.23303898$ in place of $\alpha$. Take $a_-=0.40546510,\lambda_+=1.09861229$ for the numerator and $a_+=0.40546511,\lambda_-=1.09861228$ for the denominator, as certified below. The following calculations involving pure rational numbers also check both the logarithm box and the quotient. Use $\log x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ and $z=(x-1)/(x+1)$, and the tail follows the upper bound of a geometric series.

~~~python
from fractions import Fraction as Q
def check(z,lo,hi):
    b = sum(2*z**(2*j+1)/(2*j+1) for j in range(16))
    assert lo < b < b+2*z**33/33/(1-z*z) < hi
am,ap,lm,lp,rho = [Q(k,10**8) for k in
                   [40546510,40546511,109861228,109861229,23303898]]
check(Q(1,5),am,ap)
check(Q(1,2),lm,lp)
assert Q(233,1000)+Q(1255928852,30*1000*2**30) > rho
assert (11*am-2*lp)*rho/(9*ap*(ap-lm*rho)) > Q(9669702,10**7)
~~~

So, following Section 3 of [the binary argument](binary.md), $\Pr((D_{\max}-D_{\min})/\log L>0.9669702)\to1$. This improves the lower bound. The right-tail condition in Section 4 remains open.
