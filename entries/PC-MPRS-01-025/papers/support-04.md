# Error terms in the weighted lower bound

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-025](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## The two independent inputs

The [completion theorem](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-023) uses a zero-free region for Dirichlet functions and a sufficiently large reserve of primes. The [lower estimate](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) assumes a lower bound on a single weighted sum. It is this sum that supplies the reserve. The analytic theorem alone gives no such lower bound. The [comparison with a supremum](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) permits any support of the specified cardinality. Taking an initial segment gives a particular test case.

Let $L=\log X$, $\ell=\log L$, $a=\log\ell$, $b=\log a$, $P=L/\ell^2$, $z=hP$ and $t=\log z$ with $1\le h\le a^2$. Use $I(v)=\int_0^v(e^u-1)\,du/u$, $I(s_0)=\ell$, $I(s_*)=\ell-a$, $\mu_*=I'(s_*)$, $\tau_*=s_*/t$ and $m_t=\mu_*t/\ell^2$. The window is $|\log p/t-\mu_*|\le a\sqrt\ell$. Suppose the sum of $(\log p)p^{-1+\tau_*}$ over the permitted primes in the window is at least $Le^\nu$ with $|\nu|\le Da$.

## Which errors are small enough

1. The normalized loss from omitting factors above $z\ell^B$ and squares of primes above $\sqrt z$ is $O(\ell^2(a\ell^{-B}+z^{-1/2+o(1)}))$. Taking $B>D+5$ makes this $o(e^\nu)$ even at the smallest allowed supply. Using only an $o(1)$ bound here would lose information.
2. A unit interval contains weight at least $L\ell^{-O(1)}$. An upper bound on the weight of each prime gives a lower bound on their number. For weights $v_1\le\cdots\le v_n$ and $k=\lfloor n/\ell\rfloor$, the sum of the first $k$ is at most $k/n$ times the full sum. The loss is therefore relative to the actual supply even if the assumed lower bound is weak.
3. Removing nonunits costs at most $O(a^2P)$ terms of size $\exp(-(1+o(1))\ell^2)$ each. This remains negligible after division by $Le^\nu$.
4. The exponent shift $(\nu/m_t-\epsilon)/\ell^2$ changes the weights by the common factor $\exp(-\nu+\epsilon m_t+O_D(a^2/\sqrt\ell))$. For instance one can use $\epsilon=\ell^{-1/4}$ with the preceding choices. It dominates the relative errors in the available mass. The shift costs $o(P)$ in the logarithm from the term involving $\epsilon$.
5. The variance bound $2\ell^2L$ and a safety margin $L^{2/3}$ give exceptional probability at most $2\ell^2/L^{1/3}=o(1)$. The logarithmic width $2L^{2/3}$ of the retained interval is $o(P)$.
6. At the smallest permitted completion length, $U=O(a^2P)$ and $U$ itself need not be $o(P)$. The logarithmic cost of excluding $U$ from the main product budget is offset by the multiplicity of completions. Since $\beta\le1$, using $-\beta U\ge-U$ is valid. The error $O(ra\ell)$ in the logarithm of the binomial coefficient is $o(P)$ even at the upper permitted length.

## The constant term

Let $\Delta=2a^2+ab-b^2+2b$ and $T=Ls_0/\ell+P\Delta$. The identities needed at scale $P$ are

$$
 \ell(s_*-s_0)=-a-1+o(1),\qquad
 (2a-b)s_0=\Delta-2+o(1).
$$

At $h=a$ they yield $(\tau_*L+z-T)/P=-3+o(1)$. For other $h$ the change is exactly

$$
 (h-a)-s_*\ell^2\,\frac{\log(h/a)}{(\ell-2a+b)(\ell-2a+\log h)}
 =\Phi(h)-\Phi(a)+o(1),
 \qquad\Phi(h)=h-s_0-s_0\log(h/s_0).
$$

In particular $\Phi(a)=O(b^2/a)=o(1)$. Retaining the partition function adds $1+o(1)$ because the mean log product is asymptotic to $L$ and every available logarithm is asymptotic to $\ell^2$. Together these give

$$
 \frac{\log C(X)-L+T}{P}\ge 4+\nu/m_t-\Phi(h)+o(1).
$$

If $\nu$ can be as large in magnitude as $Da$, replacing $1/m_t$ by one can alter the constant. The expansion $1/m_t=1+1/a+O((1+b)/a^2)$ is sufficient. The upper sieve constant $16/5$ is absent from this construction.

## An elementary restriction on the completion length

In a construction using $n$ reserve primes, a selection of $r$ of them and one member of each of $j$ auxiliary pairs gives at most $n^r2^j$ outcomes. Suppose $\log H\asymp y$ for the initial modulus of the completion theorem and $j=O(\ell^2)$. To cover every unit modulo any multiple $M$ of $H$ requires at least $\varphi(M)\ge\varphi(H)$ outcomes. The inequality $\varphi(H)\ge\sqrt{H/2}$ follows prime power by prime power, with the only possible loss at $2^1$. Since $\log n\le 2\ell^2$, necessarily $r\gg y/\ell^2$. This proves optimal order of the number selected in that model, without determining the best constant.
