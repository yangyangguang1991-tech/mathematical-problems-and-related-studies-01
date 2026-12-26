# Computing the three-digit critical constant

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-063](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-063) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The [paper](manuscript.pdf) proves that the distinguished rational approximations exhaust all finite limit points at the fifth-power scale. Here we give the finite calculation of the denominator reduction for width three. All scripts run from the extracted entry directory and need only Python 3.11 or later.

## Computing the periodic numerator

Write $Q=1000$, $P=Q^2$, $L=Q^P-1$ and $p=9091$. Use coefficient $Q$ at $n\equiv-1\bmod 5000$ and otherwise use the final three digits of the power sum after stripping zeros. One stable period, interpreted as coefficients of descending powers $Q^{P-1},\ldots,1$, gives the integer $U_*$. Three routes compute $U_*\bmod p$.

1. [Direct and modular calculations](../rechecks/blocks.py) first read $P+1,\ldots,2P$ in order, increasing the working modulus until the first nonzero digit and the following two more significant digits are determined. Horner evaluation gives 8097.
2. The same file then reads $3P,\ldots,2P+1$ in reverse order. The Chinese remainder theorem combines the residues modulo 64 and 15625. Off the exceptional progression, at most three trailing zeros are possible. The weighted sum again gives 8097.
3. [Calculation by residue classes](../rechecks/rows.py) groups $n=P+a+Qj$ with $1\le a\le Q$, $0\le j<Q$. For $u=a+i$ and $i=0,1,2$, the binomial theorem gives

$$
(n+i)^n\equiv u^{P+a-1}(u^Q)^j(u+Qja)\pmod P .
$$

All terms beyond the linear term vanish because $Q^2=P$. Each row has a constant weight $Q^{-a}\bmod p$ since $Q^Q\equiv1\bmod p$. The resulting sum is 8097. The first five true blocks are 006, 029, 216, 177 and 708. The stable ones are 756, 529, 216, 177 and 708. The initial adjustment is $-1501/2000$.

## Excluding a second cancellation

For $Y=10^{15000\cdot10^m}$ and $V=Y^{100}-1$, define

$$
N=Y(1+\cdots+Y^{99})^2-9Y^{10}(1+Y^{10}+\cdots+Y^{90})^2-9Y^{100}.
$$

The paper reduces the possible prime factors of the gcd to $p$. The numerator over $2000V^2$ is

$$
M=2000U_*(V/L)V-1501V^2-2000Q(A_mV+N).
$$

For $m\ge1$, divide $M$ by $p$ in the integers and multiply by the inverse of 2000 modulo $p$. The two files calculate this result using the closed residue formulas and the original numerator recurrence, respectively. In one period they give

$$
7538,\ 2643,\ 7266,\ 1651,\ 6508,\ 1171,\ 2610,\ 6936,\ 7442,\ 781.
$$

No residue vanishes, so the denominator loses exactly one factor $p$. Thus the critical constant is

$$
9000(2000/9091)^5=\frac{288000000000000000000}{62095236974623566451}.
$$
