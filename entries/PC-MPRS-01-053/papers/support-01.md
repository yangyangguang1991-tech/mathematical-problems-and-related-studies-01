# Placement of one extra real zero

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-053](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-053) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Let $k\ge3$, let $u_1,\ldots,u_{k-1}$ be distinct positive numbers, and choose $B>0$ distinct from them. Take $x=(u_1,\ldots,u_{k-1},-B)$, $P(X)=\prod_i(X-x_i)$ and

$$
f(t)=\sum_{i<k}\frac{u_i^t}{P'(u_i)}+\frac{B^t e^{i\pi t}}{P'(-B)}.
$$

The real parts of the exponents are distinct. The zeros $0,\ldots,k-2$ determine these coefficients up to a common nonzero complex multiple, because the corresponding Vandermonde matrix has rank $k-1$.

**Theorem.** Every real zero is simple. There is at most one additional real zero. Its possible positions are exactly $k+2s$ and $-2-2s$ with $s\ge0$ integral. Each position determines a unique $B$. If the positive bases are algebraic then the required parameter and the displayed coefficients are algebraic.

For bases $1,2,3,4$ the possible extra positions are $5,7,9,\ldots$ and $-2,-4,-6,\ldots$. At $B=10$ the coefficients can be scaled to $(-364,1001,-924,286,1)$. The real zero set is exactly $\{0,1,2,3,5\}$.

## Simple zeros and complete homogeneous polynomials

Only the last summand contributes to the imaginary part, so every real zero is an integer. The derivative of the imaginary part at each integer $n$ is $\pi(-B)^n/P'(-B)\ne0$. Write $h_j(x)$ for the complete homogeneous symmetric polynomial defined by $\prod_i(1-x_i z)^{-1}=\sum_{j\ge0}h_j(x)z^j$. Expanding $1/P(X)=\sum_i(P'(x_i)(X-x_i))^{-1}$ at infinity and zero gives the initial zeros and

$$
f(k-1+j)=h_j(x),\qquad
f(-1-j)=\frac{(-1)^{k+1}h_j(1/x)}{\prod_i x_i}\quad(j\ge0).
$$

If $E_i$ are independent exponential variables of mean one, the multinomial theorem and $\mathbb E E_i^r=r!$ give $j!h_j(x)=\mathbb E(\sum_i x_i E_i)^j$. All even moments are positive. For an odd index,

$$
\frac{d}{dB}h_{2s+1}(u,-B)
=-\frac{\mathbb E[E_k(\sum_i x_iE_i)^{2s}]}{(2s)!}<0.
$$

The polynomial is positive at zero and tends to minus infinity as $B\to\infty$. Write $B_s(u)$ for its unique positive root.

## Distinct parameters

Let $M=\max_i u_i$ and $r_j=h_{j+1}(u)/h_j(u)$. Multiplying all monomials of $h_j$ by the largest variable misses some monomials of $h_{j+1}$, so $r_j>M$. These ratios decrease strictly. To see this, begin with one positive variable, for which the ratios are constant. Adding another variable $v>0$ replaces a sequence $h_n$ by $H_n=\sum_{j=0}^n v^jh_{n-j}$. For $n\ge1$,

$$
H_n^2-H_{n-1}H_{n+1}
=v^nh_n+\sum_{j=0}^{n-1}v^j(h_{n-j}h_n-h_{n-1-j}h_{n+1})>0.
$$

Indeed $H_n-vH_{n-1}=h_n$ and the old ratios are nonincreasing. Pairing consecutive terms gives

$$
h_{2s+1}(u,-B)=
\sum_{\ell=0}^s B^{2(s-\ell)}h_{2\ell}(u)(r_{2\ell}-B).
$$

At a zero, $B_s$ is a positive weighted average of the indicated ratios. Thus $M<B_s\le\sum_i u_i$. At $B_s$ the next odd polynomial has value $h_{2s+2}(u)(r_{2s+2}-B_s)<0$. Consequently $B_{s+1}<B_s$. For any fixed $B>M$,

$$
(-B)^{-j}h_j(u,-B)\longrightarrow \prod_i(1+u_i/B)^{-1}>0
$$

by absolute convergence of the generating function at $-1/B$. For all sufficiently large odd indices this forces $B_s<B$, proving $B_s\downarrow M$.

An extra zero at $k+2s$ therefore corresponds to $B=B_s(u)>M$. A zero at $-2-2s$ corresponds to $B=1/B_s(1/u)<\min_i u_i$. Both lists have distinct entries and they are disjoint. The defining equations prove algebraicity for algebraic nodes.

## Approach to the endpoint

Put $N=2s+2$ and $C_i=\prod_{j\ne i}(1-u_j/u_i)^{-1}$. Partial fractions give $h_j(u)=\sum_i C_i u_i^j$. Sum the finite geometric series for $h_{N-1}(u,-B_s)=0$ to obtain

$$
(B_s/M)^N=\frac{\sum_i C_i(u_i/M)^N/(B_s+u_i)}
 {\sum_i C_i/(B_s+u_i)}.
$$

The denominator is $B_s^{k-2}/\prod_i(B_s+u_i)>0$. In the numerator only the largest base survives in the limit. The right side tends to $L=\prod_{u_i<M}(M+u_i)/(M-u_i)>1$. Taking logarithms gives $B_s-M=O_u(1/N)$. All smaller-base terms are exponentially small and the remaining quotient is smooth near $M$. Its logarithm is therefore $\log L+O_u(1/N)$, giving

$$
B_s=M+\frac{M}{N}\log L+O_u(N^{-2}).
$$

In the four-base example $N(B_s-M)\to4\log35$. The included program `outlier.py` locates the extra zero for rational inputs by testing successive odd indices. The strict convergence just proved guarantees termination outside the range of the positive bases. Between the extreme bases no extra zero is possible.
