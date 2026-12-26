# Uniform all-order expansion at the exact crossing

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-247](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-247) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Use the [normalized comparison](manuscript.pdf) and the [integer crossing rule](support-01.md). Let $d=a_0-1$ be the last index $a$ for which $W_{r+a}<0$. In particular $d=0$ is allowed. Write $k(a)=\lfloor(a+\epsilon)/2\rfloor,\ t_a=2k(a)$, and $Y=2-\epsilon+2Z$, where $\Pr(Z=i)=(1-1/q)q^{-i}$ for $i\ge0$. Put $m_j=E Y^j$ for $j\ge0$. For every integer $j\ge0$ define the nonnegative rational number

$$
B_j=\sum_{a=1}^d\sum_{\ell=0}^j m_{j-\ell}\sum_{i=1}^a i^\ell
       + r\sum_{a>d}q^{-k(a)} E(Y+t_a)^j.
$$

All quantities on the right have finite expressions. For example the ordinary geometric moments are obtained by applying $x\frac{d}{dx}$ repeatedly to $1/(1-x)$ at $x=1/q$, with the geometric normalization. The last sum pairs consecutive sites at each $k\ge1$, allowing an incomplete pair at the beginning and handling $a=1,\epsilon=0$ separately. The remaining tail is a combination of truncated geometric moments.

**Theorem.** Put $R=1-e^{H_r}D_{q,r}/M,\ \eta=q^{-(r-2)/6}$. For all $r\ge256$ and all integer alphabet sizes $q\ge2$ there is a single real $\mathcal E$ with $|\mathcal E|\le26\eta$ such that, simultaneously for all integers $N\ge1$,

$$
0\ \le\ (-1)^N\left(R-\mathcal E-\sum_{j=0}^{N-1}
               \frac{(-1)^j B_j}{r^{j+2}}\right)
 \ \le\ \frac{B_N}{r^{N+2}}. \tag{D}
$$

For fixed $N$ the total error from retaining the first $N$ terms is $O_N(((1+d)/r)^{N+2})$, uniformly in $q$, where $d=O(\log(2r))$. If $N=\lfloor r\log(q)/3\rfloor$, the total error is $O(\eta)$ uniformly. These results do not require convergence of the infinite power series at any fixed $r,q$.

**Reduction to geometric expectations.** The exact formula (5) in the main paper gives

$$
R=1-\Delta'(1)/M+\frac1M\sum_{j>r} e^{-U}Q_j g(j),
\quad
 g(j)=\sum_{a=1}^d h_a+(j-r-d-1)_+.
$$

Indeed the minimum there equals $h_a$ up to $d$ and $T_a$ from $d+1$ onward. The latter also holds for $a>r$ by monotonicity. As $h_a\le1$ for $a\le d$, $0\le g(j)\le j$.

Section 1 of the integer threshold proof gives $|\Delta'(1)-M|\le12M\eta$ and
$\sum j|Q_j-\tilde\delta_j|\le13M\eta$.
Moreover

$$
\sum j(1-e^{-U})Q_j=\Lambda\Delta'(1)\le8M^2/(r+1)\le M\eta.
$$

Thus replacing the weighted coefficients by $\tilde\delta_j$ and dropping $1-\Delta'(1)/M$ costs at most $26\eta$. This defines $\mathcal E$, independently of the truncation order. Since the quadratic model puts mass $M\Pr(Y=y)/(r+y)$ at $r+y$, its remaining term is exactly

$$
R-\mathcal E
 =\sum_{a=1}^d\sum_{i=1}^a E\frac1{(r+Y)(r+i)}
  +\sum_{a>d}q^{-k(a)} E\frac1{r+Y+t_a}. \tag{E}
$$

**Alternating bounds.** Expand each reciprocal in (E) by a finite geometric identity. For $x,y\ge0$ the error in expanding $(1+x)^{-1}(1+y)^{-1}$ through total degree $N-1$, multiplied by $(-1)^N$, equals

$$
\sum_{i=0}^{N-1}\frac{x^i y^{N-i}}{1+y}
 +\frac{x^N}{(1+x)(1+y)}.
$$

It lies between 0 and the absolute degree-$N$ term. Apply this to $x=Y/r,\ y=i/r$ and the single-factor version to $(Y+t_a)/r$, then sum to obtain (D). In particular

$$
B_0=d(d+1)/2+r\sum_{a>d}q^{-k(a)},\qquad
 B_1=\sum_{a=1}^d a(m_1+(a+1)/2)
        +r\sum_{a>d}q^{-k(a)}(m_1+t_a).
$$

Using the exact $d$ is important for the higher terms. Replacing it with the leading-order transition from the simpler minimum can alter the expansion.

**Remainder sizes.** The integer threshold gives $q^{k(d)}\le r$ for $d\ge1$. Indeed $t_d\ge (d+1)/2$ unless $d=1,\epsilon=0$, when the power equals 1. Thus $d\le1+2\log_q r$. From the strict inequality at $a=d+1$, $r q^{-k(d+1)}\le 2(d+1)$. At each subsequent pair the geometric factor decreases at least by half. All fixed moments of $Y$ are uniformly bounded since $q\ge2$. Thus $B_N=O_N((1+d)^{N+2})$. Exponential decay of $\eta$ gives the first error assertion.

For the growing order take $s=\log q/3$, so $E e^{sY}\le q^{2/3}/(1-2^{-1/3})$. The complete degree-$N$ polynomial with unit coefficients in $Y,i$ is at most $(Y+i)^N$, which is at most $N!s^{-N}e^{s(Y+i)}$. Also $e^{sd}\le q^{1/3}r^{2/3}$ and $\sum_{a>d}q^{-k(a)}e^{s t_a}\le2/(1-2^{-1/3})$. Hence

$$
\frac{B_N}{r^{N+2}}\ll\frac{N!}{(sr)^N}
 \left(\frac{d^2 q r^{2/3}}{r^2}+\frac{q^{2/3}}r\right)
 \ll q\sqrt{r\log q}\,q^{-r/3}
$$

by Stirling at $N=\lfloor sr\rfloor$. For $r\ge256$ the last expression is $O(\eta)$ uniformly, as $\sqrt{r\log q}\exp(-(r-4)\log q/6)$ is bounded. This finishes the proof.
