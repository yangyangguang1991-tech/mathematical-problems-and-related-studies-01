# An independent difference argument for two prime factors

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-181](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-181) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This note supplies a second proof of the independence step of Theorem 1 when the extraction base is $b=pq$ with primes $p<q$. The main paper handles any squarefree composite by a Fourier test. The difference proof below avoids complex roots of unity.

## Testing a fixed prime-to-base factor

Write $m=s p^\alpha q^\beta$ with $(s,b)=1$ and $\min(\alpha,\beta)=0$. Put $h=\alpha-\beta$. Suppose a constant linear combination of the series $F_w(z^m),A_w(z^m)$ is rational. Include $A$ only at widths at least two. Its coefficients are eventually periodic by the finite range of their recurrence windows. Let $D$ be an eventual period.

Process the $s$ in increasing order. For a fixed integer $k$ take large $I,J$ with $I-J=k$ and indices

$$
n=s p^I q^J v.
$$

Choose $v$ congruent to one modulo every prime-to-base part $s'$ under consideration and modulo the factor of $D$ prime to $b$. Independently choose any unit modulo $b^W$, where $W$ is the largest width. Arbitrarily large representatives exist by the Chinese remainder theorem. All these indices agree modulo $D$. Only $s'\mid s$ can contribute. The proper divisors have already been eliminated. Thus the combined coefficient in this group is constant as a function of the unit $v$.

The stripped quotient $n/m$ for a column with parameter $h$ is

$$
u_h(k,v)=
\begin{cases}
 p^{k-h}v,& k\ge h,\\
 q^{h-k}v,& k<h .
\end{cases}
$$

At the largest remaining width $w\ge2$ write $f_h,a_h$ for the coefficients of the $F,A$ columns, allowing zero.

## Eliminating unit contributions

Take $k=h$, $R=p^w q^w$. Evaluate the mixed difference

$$
g(v+d_1+d_2)-g(v+d_1)-g(v+d_2)+g(v)
$$

with $d_1=R/p$, $d_2=R/q$. For $h'<h$ the stripped quotient has a factor $p$, so both residues are unchanged under the first increment. For $h'>h$ the second increment works by the factor $q$. Each smaller width is unchanged under either increment. Both target functions equal the least residue $[v]_R$. Take $v=R-R/p-1$. The four arguments are units. Only the sum of both increments crosses $R$, so the mixed difference is $-R$. Hence $f_h+a_h=0$.

## Separating the nonunit parts

Only $f_h(F_w-A_w)$ remains at this width. Take $k=h-1$ and $R=p^w q^{w-1}$. Now the target $F_w$ equals $q[v]_R$. Its $A_w$ counterpart depends only on $v\bmod p^w$. Use $d_2=R/q$ and choose $d_1$ with

$$
 d_1\equiv R/p\pmod R,\qquad q^w\mid d_1.
$$

The congruences are compatible since $q^{w-1}\mid R/p$. This extra precision at $q$ is needed. For $h'<k$ the two residues depend at most on $v\bmod p^{w-1}q^w$, so the first increment kills both. At $h'=k$ their difference vanishes. For $h'>h$ there is a factor $q^2$, so the second increment suffices. Smaller widths are unchanged under $d_1$.

Modulo $R$ the same four positions as before yield the mixed difference $-qR$ on the target $F_w$. At $w\ge3$ all are units. At $w=2$ the possible failure is $q\mid p^2-1$. Since $q>p$ this requires $q=p+1$, hence $p=2,q=3$. In that case compare $v=1,19$ modulo 36. The earlier columns with a factor two depend only on $v\bmod18$. Those with a factor nine have equal $F$ and $A$ residues, as do the unit columns. Width one agrees as well. The target differences are $3-27=-24$ and $21-9=12$. Thus in every case $f_h=0$ and $a_h=0$.

## Width one

Descend until only the $F_1$ columns remain. Process $h$ in increasing order at $k=h$. For $h'>h$ the digit depends only on $v\bmod p$ because of the factor $q$. Take two units agreeing modulo $p$ and differing modulo $q$, possible since $q\ge3$. The target values differ, and all smaller $h$ have already been eliminated. This proves independence modulo rational functions. The regularity and specialization arguments of the main paper complete the two-prime case.
