# Arithmetic progressions with arbitrary admissible steps

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-166](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-166) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Keep the fixed signed system, finite absorption hypothesis and obstruction index $d$ of the [local paper](manuscript.pdf). For $D\ge2$ take the common Haar input $X$ and the labels $X+i u$ for $0\le i<D$, where $u\ne0$ is any multiple of $d$. Denote the first joint coincidence of counts and endpoints by $T$. Uniformly in $u,D,t$, with integer $t\ge0$,

$$
 \min\left(1,\frac{\log D}{\sqrt{t+1}}\right)
 \ll \Pr(T>t)
 \ll \min\left(1,\frac{\log(D |u|)}{\sqrt{t+1}}\right).
$$

In particular the two bounds agree up to constants whenever $|u|\le D^C$ with $C$ fixed. There is no assumption that $u$ is a unit modulo $\ell$. If $d\nmid u$, the first two labels can never have joint coincidence, by Section 2 of the paper.

**Upper bound.** A translation and reversal of the labels if necessary embeds this progression in a block of $1+(D-1)|u|/d$ labels spaced by $d$. All of them agree at the merger of the entire block. Apply Theorem 2.

**Lower bound.** Put $v=\max\{j:\ell^j\mid u\}$ and $w=u/\ell^v$. The first $v$ digits agree across all labels. Conditional on the prefix at that time we again have a Haar input with common count and step $m^{K_v} w$. The step is nonzero modulo $\ell$. For an interval of $j$ more rounds the classes giving the same residue word are the classes of $i$ modulo

$$
                    g_j=\frac{\ell^j}{\gcd(\ell^j,w)} .
$$

Indeed residue words distinguish inputs modulo $\ell^j$ by the successive unit coefficients of the free tail. Each quotient $g_{j+1}/g_j$ is a divisor of $\ell$ at least two. To see strict growth choose a prime $p$ with $\nu_p(w)<\nu_p(\ell)$ and track the exponent of $p$. This argument includes composite $\ell$.

For $D\ge\ell$ take $r=\lfloor\log_\ell D\rfloor$. Since $g_r\le D$, every node through depth $r-1$ has at least two children. Designate two at each node in advance. Conditional on the digits read so far, their next residues are each uniform and differ by a nonzero constant modulo $\ell$. Follow the child with the larger branch indicator, resolving ties by a fixed rule. Along a second path use the smaller indicator. The first path has $r$ further nonzero branches, while the conditional probability of a zero on the second path at each step is $2/\ell$. Choosing descendants preserves all earlier digits. For the resulting gap $S$ we therefore have

$$
         0\le S\le r,\qquad \mathbb E S=2r/\ell,\qquad
         \Pr(S\ge r/\ell)\ge 1/(\ell-1).
$$

The last statement follows by bounding the expectation separately on the event and its complement. The choice uses only the first $v+r$ digits. On the displayed event there has been no full merger by $v+r$. For later times the conditional probability that the chosen gap has stayed positive for $t-v-r$ further steps is at least a constant times $\min(1,r/\sqrt{t+1})$ by the simple-walk comparison and reflection argument of Section 13. For $2\le D<\ell$, take the first two labels. With probability $2/\ell$ their gap is one at time $v+1$, and the same comparison suffices.

The restriction on step growth in the matching statement cannot simply be discarded. With $D=2$ and $u=d\ell^v$ the two labels have equal residues but distinct endpoints through time $v$. In particular no uniform upper bound of order $1/\sqrt{t+1}$ can hold for all such steps at $t=v$.

See the [growing-family argument](support-02.md) for the limiting coefficient under joint growth of time and diameter.
