# Prime sums and smooth shifted primes

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The estimates below play different roles. The character bound applies on the full set of primes. A separate result supplies primes with smooth predecessors. We write $P^+(n)$ for the largest prime divisor of $n$, with $P^+(1)=1$, and use natural logarithms. A positive integer is $z$-smooth if all its prime factors are at most $z$.

## I. Nonprincipal primitive characters

In the [account by Kohlmeyer, Kruer, Howe and Huffman](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/MATHEMATICAL-ACCOUNT.md), the relevant zero-free region is $\Re s>23/24$. See [Challenge.lean, line 354470](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470) and the [weighted estimate at line 354508](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508). Combining these two declarations gives an absolute implied constant such that every nonprincipal primitive Dirichlet character $\chi$ of conductor $f$ satisfies

$$
\left|\sum_{p\le x}\chi(p)\log p\right|\ll x^{95/96}\log(fx),\qquad x\ge2.
$$

Partial summation gives the same upper bound for the unweighted sum. Replacing a character of modulus $r$ by its inducing primitive character changes that sum by at most $\omega(r)$, the number of distinct prime factors of $r$.

In [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022), let $\chi_1,\chi_2$ be primitive characters of conductors at most $D$, and let $\psi$ be a character modulo the integer $m$. The product $\chi_1\overline{\chi_2}\psi$ has a modulus at most $mD^2$. If the product is nonprincipal, the sum over any interval of primes in $[2,Y]$ is

$$
O\!\left(Y^{95/96}(\log Y+\log D)\right)
=O(Y^{95/96+1/180})=o(N)
$$

when $m\le Y^{1/250}$, $\log D\le Y^{1/180}$ and $N\ge Y^{1-1/250}$. Indeed, $95/96+1/180+1/250+2/5000<1$, which gives even $o(N Y^{-2/5000})$. If the conductor of $\chi_1\overline{\chi_2}$ does not divide $m$, no such twist can be principal. Character orthogonality then restricts the sum to any given reduced residue class. This argument sums over ordinary primes. Controlling large correlations on a smooth subset requires a separate counting argument.

## II. Smooth predecessors in a wide interval

[ExpandedFrontier.lean, line 97895](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/ExpandedFrontier.lean#L97895) formulates the following supply estimate. For every fixed $0<d<1/4$ and $\sigma>0$, all sufficiently large $x$ satisfy

$$
\#\{p\text{ prime}:2x<p\le33x,\ P^+(p-1)\le x^d\}\ \ge x^{1-\sigma}.
$$

For the deduction from a weighted lower bound, see [the reduction](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/ExpandedFrontier.lean#L139605), the [version with a weaker zero-free hypothesis](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/WeakCandidateTarget.lean#L1620) and the [final assembly](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/ActualErdos1057Target.lean#L545). A definition alone supplies no proof. The [single-file development](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L356078) gives the wider context. The assertion about shifted primes is an intermediate input. The final estimate for the number of Carmichael numbers does not imply it.

Set $Y=y^u$ for fixed $u\ge200$, $x=Y/33$ and $d=1/u$. Then $x^d\le y$, and the interval becomes $(2Y/33,Y]$. For every fixed $\epsilon>0$ one may first choose $0<\sigma<\epsilon$, then absorb the constant $33^{\sigma-1}$ for sufficiently large $Y$. This gives $Y^{1-o(1)}$ primes with smooth predecessors in that interval. It gives no uniformity for growing $u$ and no restriction to a prescribed residue class. Another approach for fixed $u$ uses the continuous law of the largest component in [OpenAI, Theorem 1.1](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026).

## III. A fixed reduced residue class

Use [Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815v1#page=2) with the linear form $n-1$. Write $L=\log Y$, $w=L^B$ for a sufficiently large fixed $B$, and put

$$
\Lambda_w(n)=\prod_{q\le w,\ q\ {\rm prime}}\frac{\mathbf1_{q\nmid n}}{1-1/q}.
$$

For fixed $0<\eta<1/2$ and every multiplicative $f$ with $|f|\le1$, possibly depending on $Y$, the comparison is

$$
\sum_{p\le Y}(\log p)f(p-1)=\sum_{2\le n\le Y}\Lambda_w(n)f(n-1)+O_\eta(YL^{-1/2+\eta}).
$$

We deduce that for fixed $u>1$, $m\ge1$ and $(a,m)=1$,

$$
\#\{p\le Y:p\equiv a\bmod m,\ P^+(p-1)\le Y^{1/u}\}
\sim\frac{\rho(u)}{\varphi(m)}\frac{Y}{\log Y},
$$

where $\rho$ denotes the Dickman function.

**Reduction to multiplicative functions.** Write $h=(a-1,m)$, $M=m/h$ and $b=(a-1)/h$. Then $(b,M)=1$. For $v\ge1$, orthogonality gives

$$
\mathbf1_{v\equiv a-1\bmod m}
=\frac{\mathbf1_{h\mid v}}{\varphi(M)}
\sum_{\chi\bmod M}\overline{\chi(b)}\chi(v/h),
$$

where the right side is zero when $h\nmid v$. This includes $M=1$. In each summand, for $q^e\Vert h$ the factor at $q$ is $H(j)=0$ for $j<e$ and $H(j)=\chi(q^{j-e})$ otherwise, with $j=v_q(v)$. Write $H=(H+\mathbf1_{\{0\}})-\mathbf1_{\{0\}}$. Both terms are bounded in modulus by one and take the value one at zero. Expanding over the finitely many primes dividing $h$ gives a finite linear combination of bounded multiplicative functions. Multiplication by the indicator of $Y^{1/u}$-smoothness preserves those properties. Thus the total error of the comparison is $o(Y)$ for fixed $m$.

**Evaluation of the model.** Set $z=Y^{1/u}$. Use inclusion-exclusion over squarefree $d\le Y$ all of whose prime factors exceed $z$, including $d=1$, with $d\mid n-1$. The sum of $1/d$ over these integers is $O_u(1)$ by Mertens' estimate. Write $T=Y\exp(-\sqrt L)$. For $d>T$ remove one prime factor $q$ and put $r=d/q$. The remaining prime lies in $(\max(z,T/r),Y/r]$. The endpoint ratio is at most $\exp(\sqrt L)$ and the lower endpoint is at least $z$. Mertens' estimate therefore bounds the sum of $1/q$ by $O_u(1/\sqrt L)$ uniformly in $r$. Summing $1/r$ gives the same order for the tail. Since $n\ge2$ there are at most $Y/d$ possible $n$ for each $d$. Even with the weight $O(\log w)$, the total tail is $o(Y)$.

For $d\le T$, eventually $w<z$ and $w$ exceeds every prime divisor of $m$. Sieve out primes $q\le w$ with $q\nmid m$ by the adjacent Bonferroni bounds of orders $k$ and $k+1$ with $k=\lfloor\log L\rfloor$. The congruences $n\equiv a\bmod m$ and $n\equiv1\bmod d$ are compatible with each selected set of divisibility conditions by the Chinese remainder theorem. The total rounding error, including the weight, is

$$
O\!\left(T(w+1)^{k+1}\log w\right)=o(Y).
$$

With $S=\sum_{q\le w}1/q$ over primes, the gap between the two main terms is $O_u(Y\log w\,S^{k+1}/(k+1)!)=o(Y)$, since $S=O(\log\log w)$. Restoring the full Euler product cancels the normalization except at primes dividing $m$. Each $d$ thus contributes the main term $Y/(\varphi(m)d)$ before multiplication by $\mu(d)$.

Applying the same large-prime inclusion-exclusion to ordinary integers gives the model sum $\Psi(Y,z)/\varphi(m)+o(Y)$, where $\Psi$ counts smooth integers up to $Y$. Here the rounding error for $d\le T$ is $O(T)$, and the same tail bound applies. The Dickman limit $\Psi(Y,Y^{1/u})/Y\to\rho(u)$ finishes the weighted estimate. Primes below $Y/L^2$ contribute $o(Y/L)$ to the count. Above this cutoff $\log p/L=1+o(1)$ uniformly, giving the stated unweighted asymptotic.

## IV. Growing smoothness parameters

[PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) uses [Hughes, Theorem 5](https://arxiv.org/pdf/2612.15815v1#page=2). For a fixed positive integer $C$, the majorant becomes the $C$-fold divisor function $d_C$. The lower threshold for $B$ may now depend on $C$. The error in the comparison becomes $O_{\eta,C}(YL^{C(1/2+\eta)-1})$. This exponent comes from the statement of Theorem 5. A lower bound on the model in the growing range requires a separate argument. Part III takes $u$ fixed before passing to the limit.

## Scope of the external evidence

* The [release report](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/verification/standalone-2026-10-10/report.md) describes a standalone source of 17,716,380 bytes. Its downloaded SHA-256 is `20df80a9cba8503fe6cfceeccc6de2e7b7db94beb0532eed064ca1e2a65ff667`. The [project audit](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/verification/modular__canonical__audit-target.log) lists the axioms propext, Classical.choice and Quot.sound for the final counting statement. Our inspection covered the indicated source text and public reports. We did not replay the entire Lean development.
* [Granville with Claude](https://arxiv.org/abs/2612.25606) gives a second proof of the overall count $C(x)=x^{1-o(1)}$. Its more precise conclusion about Pomerance's conjecture assumes a quantitative lower bound for smooth predecessors. Neither the overall count nor that conditional implication replaces the estimates for an exact number of factors in a prescribed class.

## The named inputs in the comparison theorem

The [theorem index](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/docs/STATEMENTS.md) and [replay notes](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/docs/NANODA-REPLAY.md) identify the external hypotheses. The following comparisons concern the statements. A local kernel replay is outside the evidence recorded here.

* [Ford, Theorem 1](https://arxiv.org/pdf/1910.08209#page=1) supplies both the Riemann and Hurwitz zeta bounds. The constants are $76.2$ and $4.45$ for $1/2\le\sigma\le1$, $t\ge3$, with the additional subtraction $u^{-s}$ in the Hurwitz case $0<u\le1$. Compare the [Riemann definition](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/src/ZsDefs.lean) and [Hurwitz definition](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/src/MsDefs.lean#L39-L43).
* [Pollack, Theorem 1.1](https://www.pollack-math.net/brunmultiplicative4.pdf#page=2) supplies the additional input for Theorem 5. Compare [PClass and Pollack11](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/src/TruncDefs.lean#L49-L62). The bounds on prime powers and on general integers are fixed before the function is chosen. The excluded residue classes are nonzero and $x^\beta<y\le x$ with $0<\beta<1/2$.
* The [zero-free condition](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/src/MsDefs.lean#L33-L37) for $q\ge3$, $|t|\ge10$ has lower boundary strictly above $23/24$, by direct substitution in its denominator. Nonprincipal primitive factors are covered by the weak zero-free statement of Part I. For the zeta factor of a principal character, use the Riemann statement in [Sutherland's verification report](https://math.mit.edu/~drew/shortgrh/). The missing Euler factors of an imprimitive character have zeros only on the imaginary axis.
* The remaining [Möbius sum estimate SWIK](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/src/MsDefs.lean#L44-L50) is attributed by Hughes to Iwaniec and Kowalski, Corollary 5.29, (5.80). The following deduction supplies the needed bound directly from the same weak zero-free statement used in Part I.

### A direct proof of the Möbius sum estimate under the zero-free input

Let $\chi$ be primitive modulo $q>2$, hence nonprincipal. Write $\mu$ for the Möbius function. For each fixed $A>0$ we need

$$
 \left|\sum_{n\le x}\mu(n)\chi(n)\right|\ll_A\sqrt q\,x(\log x)^{-A}
 \qquad(x\ge2).
$$

For $q\ge(\log x)^{2A}$ this follows by absolute values. Otherwise put $\delta=1/48$. On $1-\delta\le\sigma\le2$,
$|1/L(\sigma+it,\chi)|\ll(q(2+|t|))^C$ for an absolute $C$. Indeed on the disc centered at $2+it$ of radius $33/32$, the real part exceeds $23/24$ and partial summation gives $|L|\ll q(2+|t|)$ since the partial sums of $\chi$ have modulus at most $q$. Normalize the analytic logarithm at the center by its absolutely convergent series. Borel–Carathéodory on the smaller disc of radius $49/48$ gives $|\log L|\ll\log(q(2+|t|))$, proving the bound.

Choose an integer $k>C+2$. The inverse Mellin kernel with denominator $s(s+1)\cdots(s+k)$ gives

$$
 F(x)=\frac1{k!}\sum_{n\le x}(x-n)^k\mu(n)\chi(n)
 =\frac1{2\pi i}\int_{\Re s=2}
 \frac{x^{s+k}\,ds}{s(s+1)\cdots(s+k)L(s,\chi)}.
$$

The identity follows by the beta integral for $(1-v)_+^k/k!$ and absolute convergence. Shifting to $1-\delta$ yields $F(x)\ll q^C x^{k+1-\delta}$, since the horizontal sides vanish and the new integral is absolutely convergent. Take the $k$th forward difference with step $H=x^{1-\delta/(2k)}$ and divide by $H^k$. The kernel for each $n$ is then the average of the indicator $x+u_1+\cdots+u_k>n$ over $[0,H]^k$, by repeated integration. It equals one for $n\le x$, vanishes for $n\ge x+kH$ and always lies in $[0,1]$. Consequently

$$
 \left|\sum_{n\le x}\mu(n)\chi(n)\right|\ll_k q^C x^{1-\delta/2}+H+1.
$$

For $q<(\log x)^{2A}$ both terms are $O_A(x(\log x)^{-A})$. This proves the named estimate, independently of the book locator.

## Uses in this volume

* Parts I and II supply the fixed-proportion argument in [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034) and the unrestricted Carmichael number arguments in [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015), [PC-MPRS-01-038](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-038) and [PC-MPRS-01-047](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-047).
* The bounded tree count in [PC-MPRS-01-018](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-018) and the cyclic number argument in [PC-MPRS-01-038](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-038) are independent of these estimates.
* [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032), [PC-MPRS-01-049](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-049), [PC-MPRS-01-035](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-035) and [PC-MPRS-01-039](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-039) use Parts I and III. [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) uses Parts I and IV.
