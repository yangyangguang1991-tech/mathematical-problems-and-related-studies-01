# Third-order expansion for the partition bound

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-052](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-052) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Keep the notation of Theorem 2 of the main paper. Put $\ell=\log2$, $c=-2(1+\log\ell)$, $t=2\log n+c$ and $s=(1+2\ell)\log n+\log(2\pi)+(1+\ell)c$. Define

$$
d=\ell/4+\ell^2/8,\qquad v=1/6+(1+\ell)s+2dt^2+2e^{-c}.
$$

Then the unique positive solution of $A_n(\theta_n)=1$ satisfies

$$
-\log\theta_n=\frac tn+\frac{s}{n^2}+\frac{v}{n^3}+o(n^{-3}).
$$

This concerns the sum of absolute partition weights. Cancellation may change the location of an actual reliability zero.

## Expansion at the dominant pole

Take $\tau=t/n+s/n^2+(v+x)/n^3$ for fixed $x$. The summable majorant used in Theorem 2 remains summable after multiplication by $j^6$. The second-order expansion, uniform in each fixed disc, is

$$
1+P_n(z)=e^z[1+\tau z^2/2+\tau^2(z^4+4z^3+2z^2)/8]+O_R(\tau^3).
$$

This follows from $[j(j-1)]^2=(j)_4+4(j)_3+2(j)_2$ with falling factorials. Taking the logarithm near $\ell$ gives $z+\tau z^2/2+\tau^2(z^3/2+z^2/4)+O(\tau^3)$. At the positive solution of $P_n(\rho_n)=1$ this equals $\ell$. Hence

$$
\rho_n=\ell-\ell^2\tau/2-\ell^2\tau^2/4+O(\tau^3),\qquad
\log\rho_n=\log\ell-\ell\tau/2-d\tau^2+O(\tau^3).
$$

The coefficient estimate of the main paper and the Stirling correction $1/(12n)$ now give

$$
\log S_n=
\frac{1/12+(1+\ell)s/2+dt^2-(v+x)/2}{n}
+O((\log n)^3/n^2).
$$

## Contribution of a large block

In (3) of the paper the term with $j=1$ is $ne^{-(n-1)\tau}=e^{-c}/n+o(1/n)$. For $j=2,3,4$ the coefficient of fixed order stays bounded, and the individual terms are $O(n^{-j})$. For $j\ge5$ the geometric majorant of ratio $O(n^{-1/2})$ gives a total of $O(n^{-5/2})$. Combining these estimates with the displayed expansion yields $A_n(e^{-\tau})=1-x/(2n)+o(1/n)$. Apply this at $x=\pm\epsilon$ and use strict monotonicity.
