# Exponent counts on the negative branch and prescribed common divisors

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-046](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-046) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

A parity obstruction rules out the stated gcd condition in Underwood's quadratic congruence. With the gcd prescribed instead, we count all admissible exponent classes by reducing to a period of the power of two. The negative branch gives a closed formula. We prescribe its gcd support at any finite set of primes and count Carmichael examples at each sufficiently large odd length.

## 1. The literal condition and a variant

In the section on $x^2-y$ at [Paul Underwood's PrimePages profile](https://t5k.org/bios/page.php?id=181), take an odd nonsquare $N>1$, $t=(N-1)/2$, $r>0$ integral and $y=2^r$. The conditions include $(r-1,N-1)=1$ and Jacobi symbol $(y/N)=-1$. The first makes $r$ even, so $y$ is a unit square and its symbol is one. Thus no such choice exists. The stated verification range on that page does not determine an intended amendment.

Here we instead prescribe $(r-1,N-1)=2h$ for a positive integer $h$. This is a separate counting problem. We retain

$$
(y/N)=-1,\quad 2^{N-1}\equiv1,\quad y^t\equiv-1,\quad
 (1+Z)^{N+1}=1-y\quad\text{in }(\mathbb Z/N\mathbb Z)[Z]/(Z^2-y).
$$

Scalar congruences without a modulus are modulo $N$. Count $1\le r\le N-1$.

## 2. Full period formula

The scalar conditions require $r$ odd, $(2/N)=-1$ and $2^t\equiv-1$. Indeed $(2^t)^2\equiv1$, and raising $2^t$ to the odd power $r$ gives $-1$. Conversely these three requirements suffice for the scalar conditions. In fact $2^t\equiv-1$ alone implies $(2/N)=-1$. Write $s=v_2(N-1)$. For each prime $p\mid N$, $v_2(\operatorname{ord}_p(2))=s$, hence $v_2(p-1)\ge s$. The primes with equality are exactly those with $(2/p)=-1$ by Euler's criterion. Their number with multiplicity is odd by multiplying the factors of $N$ modulo $2^{s+1}$. This is the argument of [Pomerance, Selfridge and Wagstaff, Theorem 3](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=7). In particular $N\equiv3$ or $5\bmod8$.

Assume $2^t\equiv-1$. Write $2d=\operatorname{ord}_N(2)$, so $d\mid t$ and $t/d$ is odd. Use

$$
E(Y)=\sum_{i=0}^{t}\binom N{2i}Y^i,\qquad
 O(Y)=\sum_{i=0}^{t}\binom N{2i+1}Y^i .
$$

Let $J$ consist of the residues $j\bmod d$ with $E(2^{2j+1})\equiv1$ and $O(2^{2j+1})\equiv-1$. This is a finite scalar criterion independent of $h$. In fact $1-y$ is a unit because $y^t\equiv-1$ modulo every prime dividing $N$. Cancel $1+Z$ from the ring equation to obtain $(1+Z)^N=1-Z$. Comparing the two coefficients gives exactly $J$. In particular for $N$ prime all residues belong to $J$ by the binomial theorem.

**Theorem.** The requested count is zero unless $h\mid t$. Otherwise put $g=(h,d)$. The count is

$$
\frac{\varphi(t/h)}{\varphi(d/g)}
 \#\{j\in J:(j,d)=g\}. \tag{1}
$$

To see this, write $r=2i+1$ with $i\bmod t$. Then $(i,t)=h$ is equivalent to $i=hw$ with $w$ a unit modulo $t/h$. For $i\equiv j\bmod d$ this requires $(j,d)=g$. Conversely under that condition $w$ must lie in the one unit class $(j/g)(h/g)^{-1}\bmod d/g$. Since $d/g\mid t/h$, reduction of units onto that modulus is surjective by the Chinese remainder theorem. This proves (1), with the trivial unit group at modulus one. The argument allows nonsquarefree $N$.

## 3. The negative branch

Impose also $y\equiv-1$. Now $t$ is odd and $N\equiv3\bmod8$. Conversely if $N\equiv3\bmod4$ and $2^t\equiv-1$, the scalar conditions hold for $r=t$. In the ring with $Z^2=-1$,

$$
(1+Z)^{N+1}=(2Z)^{t+1}=(-2)(-1)=2
$$

since $t\equiv1\bmod4$. Thus the admissible composite moduli are exactly [A244628](https://oeis.org/A244628). Within this branch $r\equiv d\bmod2d$, so only $j=(d-1)/2$ occurs in (1). It is coprime to $d$. The answer reduces to

$$
\begin{cases}
 \varphi(t/h)/\varphi(d)&h\mid t,\ (h,d)=1,\\
 0&\text{otherwise}.
 \end{cases} \tag{2}
$$

There are $t/d$ exponents in total. The possible values of $h$ are the divisors of the largest divisor $U$ of $t$ coprime to $d$. In particular $h=1$ occurs at $r=t$.

There is a useful local simplification even when $N$ is not Carmichael. Let $p\mid N$ satisfy $p-1\mid N-1$. Then $v_2(p-1)=s$, so $y$ is a nonsquare at $p$. In $\mathbb F_{p^2}$ put $z^2=y$ and $w=(1-z)/(1+z)$. Frobenius sends $z$ to $-z$. Thus $w^{p+1}=1$ and the ring equation modulo $p$ is equivalent to

$$
w^{(N-p)/(p-1)}=1,
$$

since $(1+z)^{p-1}=w$. If $(p+1,(N-p)/(p-1))=4$, then $w^2=-1$ since $w\ne\pm1$. Expanding $(1-z)^2=-(1+z)^2$ gives $y=-1$ at this prime.

Take $N=476971=11\cdot131\cdot331$. The three orders of two are $10,130,30$, respectively, so $d=195$, $t=195\cdot1223$. Use the local argument only at $131$, where $(N-p)/(p-1)=3668$ and $(132,3668)=4$. Thus $r\equiv65\bmod130$. Of $65,195,325\bmod390$, the first and third give $E(y)\equiv53,91\bmod331$, respectively, by binomial expansion or repeated squaring. Only $195$ remains and it gives $y=-1$ globally. There are 1222 exponents with gcd two and one with gcd 2446. This example is not Carmichael since $330\nmid N-1$.

## 4. Prescribing the support at finitely many primes

**Theorem.** Let $H,W$ be coprime positive odd integers. There are Carmichael numbers $N\equiv3\bmod8$ with every prime divisor three modulo eight, satisfying

$$
H\mid t,\qquad (t/H,H)=1,\quad(t,W)=1,\quad
 (\operatorname{ord}_N(2),H)=1. \tag{3}
$$

Thus $U$ has precisely the valuations of $H$ at all primes of $HW$. Every $h\mid H$ occurs in (2) on the same modulus. Primes outside this finite set are left unrestricted. For fixed $b>1$, at each sufficiently large odd length $R$ the logarithm of the count through $R^{bR}$ is

$$
(b-1)R\log R+O_{H,W,b}(R\log\log R). \tag{4}
$$

Without fixing the length the count through $X$ is $X^{1-o(1)}$.

For $H=W=1$, [Baillie, Fiori and Wagstaff, p. 19](https://arxiv.org/pdf/2006.14425#page=19) explain infinitude using Wright's method. We first give an argument with a fixed positive exponent using [D. Larsen, Proposition 1](https://arxiv.org/pdf/2504.09056v2#page=6). Only the stronger counts use the appended estimates.

**A fixed prime.** Put $S=\operatorname{rad}(H)$, taking $\operatorname{rad}(1)=1$. Choose a prime $P$ satisfying

$$
P\equiv3\bmod8,\quad P\equiv1+H\bmod HS,\quad
 P\equiv-1\bmod W,\quad 2\in(\mathbb F_P^\times)^H.
$$

For $H=W=1$ take $P=3$. To justify existence generally, put

$$
F=\mathbb Q(\zeta_H),\qquad K=F(2^{1/H}),\qquad L=\mathbb Q(\zeta_{8HSW}).
$$

Two is unramified in $F$. Eisenstein at a prime above two gives $[K:F]=H$. This is the splitting field over $\mathbb Q$ of $X^H-2$, and the cyclic group over $F$ is generated by multiplying $2^{1/H}$ by $\zeta_H$. Complex conjugation inverts that generator, so the commutator subgroup contains its square. Since $H$ is odd and $F/\mathbb Q$ abelian, the commutator subgroup is exactly $\operatorname{Gal}(K/F)$. Hence $K\cap L=F$.

The three reduced congruences define an automorphism of $L$ fixing $F$. It combines with the identity on $K$ to give a unique automorphism of $KL$. This is central since conjugation preserves both restrictions. By Chebotarev the corresponding primes have density $1/(H\varphi(8HSW))$. They split completely in $K$, giving the required power condition. For such $P$,

$$
\operatorname{ord}_P(2)\mid (P-1)/H,\qquad ((P-1)/H,H)=1 .
$$

**The other factors.** Put $D=(P-1)/2$ and $Q=8DSW$. We have $HS\mid Q$ and $(P,Q)=1$. Take a unit class $a\equiv3\bmod8$, $a\equiv-1\bmod DSW$. Then $(a-1,Q)=2$ and $a^2\equiv1\bmod Q$. Apply Larsen's proposition with $m_0=P$, $\ell_0=2$, $q_0=Q$, $a_0=a$. It supplies squarefree $\Pi$ coprime to $2P$, of even length, with every $p\mid\Pi$ in this class and $(p-1)/2\mid P\Pi-1$. Discard $\Pi=1$. Then $N=P\Pi\equiv P\bmod Q$, giving $P-1\mid N-1$ and the required conditions on $t$. Every other predecessor divides $N-1$ since its half is odd. Korselt's criterion applies. For every $p\mid\Pi$ we have $(p-1,H)=1$. This and the order at $P$ prove (3). Euler's criterion gives $2^t=-1$ since $t/((p-1)/2)$ is odd for every $p\mid N$. Also $2^{t/H}=-1$ since $d\mid t/H$ with odd quotient. Using cutoff $X/P$ and a smaller error exponent gives at least $X^{1/168-\varepsilon}$ examples for fixed $\varepsilon>0$ and all large $X$.

**Exact lengths.** For (4) use Appendix B with modulus $PQ$, forced divisor $P$ and $R-1$ primes in the class $v\equiv a\bmod Q$, $v\equiv-1\bmod P$. Then $(v-1,PQ)=2$ and $Pv^{R-1}\equiv1\bmod P-1$ since $R$ is odd. This gives (Q) of Appendix B. All preceding deductions from the congruence conditions and Korselt's criterion remain valid. The upper bound ignores the conditions on the primes. This proves (4). For any fixed $b>1$ choose the largest odd $R$ with $R^{bR}\le X$. Then $bR\log R\sim\log X$. The lower limit of the logarithmic exponent is at least $1-1/b$, and $b$ is arbitrary.

For a finite example, $37870128451=619\cdot2267\cdot26987$ gives $H=175$, $W=1$. Direct order and divisibility checks in the included program exhibit exponents for $h=1,5,7,25,35,175$.

## Appendix A. Exact products

We include the counting arguments of [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) and [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032). Their notation is local to each appendix. The main text uses these appendices only for the stronger counts.

## Theorem

Let $y\to\infty$, $Y\ge y^{200}$ and $(\log Y)^2=o(y)$. Allow an integer $1\le m\le Y^{1/250}$ and a residue $a$ with $(a,m)=1$. Let $L$ be a positive integer whose prime factors are at most $y$. Set

$$
D_0=(L,m),\qquad h=\lceil12\log Y\rceil,\qquad D=LY^{2h}.
$$

Assume that $\log D\le Y^{1/180}$. Let $\mathcal A$ denote the primes $p\in(\sqrt Y,Y]$ with $p\equiv a\bmod m$ and $\mathcal Q$ those in $\mathcal A$ above $Y/2$. Suppose that $(q-1,m)\mid D_0$ for every $q\in\mathcal Q$, and that $\mathcal P\subseteq\mathcal A$ consists of $N\ge Y^{1-1/250}$ primes with $p-1\mid L$.

Assume the prime sum estimate in the next section. Then there exist $h$ pairs $(q_i,q_i')$ of primes in $\mathcal Q$, all $2h$ primes distinct, with the following property. Write

$$
L'=\operatorname{lcm}(L,q_i-1,q_i'-1:1\le i\le h),
$$

$$
G=(\mathbb Z/L'\mathbb Z)^\times,\qquad K=\ker\big(G\longrightarrow(\mathbb Z/D_0\mathbb Z)^\times\big).
$$

Remove from $\mathcal P$ the paired primes and any prime dividing $L'$. The remaining set $\mathcal P'$ has size $n\ge N-4h$. Uniformly for integers $r$ and targets $b\in G$ satisfying

$$
\min(r,n-r)\ge 15000\,\frac{\log D+\log Y}{\log Y},\qquad b\equiv a^{r+h}\pmod{D_0},
$$

the number of ways to select an $r$-element subset of $\mathcal P'$ and one prime from each pair with overall product $b$ modulo $L'$ is

$$
(1+o(1))\frac{2^h}{|K|}\binom nr.
$$

In particular the range contains $12(\log D+\log Y)\le r\le N/2$ for all sufficiently large $Y$. Incompatible targets have count zero. The compatibility condition is vacuous for $D_0=1$.

## The analytic input and exceptional characters

We use the bound

$$
\left|\sum_{p\le x}\chi(p)\log p\right|\ll x^{95/96}\log(fx)\qquad(x\ge2)
$$

for nonprincipal primitive Dirichlet characters of conductor $f$, with an absolute implied constant. See [Kohlmeyer, Kruer, Howe and Huffman, the zero-free result](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470) and [its prime sum consequence](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508). These are external inputs. Partial summation removes the logarithmic weight. For an imprimitive character modulo $d$, returning to the inducing character changes the unweighted sum by at most the number of prime divisors of $d$. Set $\eta=Y^{-1/5000}$. A nonprincipal character modulo $d\le mD^2$ has sum

$$
O(Y^{95/96}(\log Y+\log D))=o(N\eta^2)
$$

on any interval of primes up to $Y$, since $95/96+1/180+1/250+2/5000<1$. If the conductor of a character modulo $d\le D^2$ does not divide $m$, then no twist by a character modulo $m$ is principal. Orthogonality therefore gives the same bound on $\mathcal A$ and $\mathcal Q$.

Let $\mathcal X$ consist of all primitive characters $\chi$ with $f\le D$, $f\nmid m$ and

$$
\left|\sum_{p\in\mathcal P}\chi(p)\right|\ge N\eta.
$$

Group them according to whether the conductor of their quotient divides $m$. More precisely, lift all characters to a common multiple of their conductors and $m$. Two lifts are equivalent when their quotient comes from a character modulo $m$. Each class contains at most $\varphi(m)$ characters by uniqueness of primitive inducing characters. For a pairwise estimate one takes the quotient at the least common multiple of just the two conductors, at most $D^2$. This avoids introducing the extra primes of the common modulus into the sums.

Choose one representative $\chi_j$ from each of the $J$ classes, and phases $c_j$ of modulus one making $c_j\sum_{p\in\mathcal P}\chi_j(p)$ real and positive. By Cauchy–Schwarz and the uniform bounds for quotients of inequivalent characters,

$$
J^2N\eta^2\le\sum_{p\in\mathcal A}\left|\sum_{j=1}^J c_j\chi_j(p)\right|^2
 \le J|\mathcal A|+o(J^2N\eta^2).
$$

For $J>0$ absorb the error and divide by $JN$. Together with the empty case this gives $|\mathcal X|\ll \varphi(m)|\mathcal A|/(N\eta^2)\le Y^{2/250+2/5000}$. This estimate uses the analytic input on $\mathcal A$ only. No cancellation on the arbitrary subset $\mathcal P$ is assumed.

## Choosing the reserve before enlarging the modulus

Draw $2h$ primes from $\mathcal Q$ independently and uniformly with replacement. Pair consecutive draws. For each $\chi\in\mathcal X$ a single pair satisfies

$$
\mathbb E\left|\frac{\chi(q)+\chi(q')}2\right|^2
 \le\frac12+\frac12\left|\frac{\sum_{q\in\mathcal Q}\chi(q)}{|\mathcal Q|}\right|^2
 =\frac12+o(1).
$$

Indeed $|\mathcal Q|\sim Y/(2\varphi(m)\log Y)$ uniformly. In character orthogonality the principal character gives this main term by the ordinary prime number theorem. The remaining terms after averaging contribute $O(Y^{95/96}\log(Ym))$, which is smaller even at the upper limit for $m$. The same argument gives $N\le|\mathcal A|\ll|\mathcal Q|$. A character is taken to vanish at nonunits. Independence and Cauchy–Schwarz give

$$
\mathbb E\sum_{\chi\in\mathcal X}
 \prod_{i=1}^h\left|\frac{\chi(q_i)+\chi(q_i')}2\right|
 \ll Y^{2/250+2/5000}(1/2+o(1))^{h/2}=o(1).
$$

The collision probability is $O(h^2/|\mathcal Q|)=o(1)$. The conditional expectation given no collision is bounded by the last expectation divided by the probability of no collision. Fix distinct pairs making the displayed sum $o(1)$.

Now construct $L'$. It is at most $D$, and $(L',m)=D_0$ by the gcd hypothesis on $\mathcal Q$. Every paired prime is a unit modulo $L'$. Indeed, it exceeds $y$, and no prime above $Y/2$ can divide an even positive integer below $Y$ for sufficiently large $Y$. Each of the $2h$ new factors in the least common multiple has at most one prime factor above $\sqrt Y$. The old modulus has none, so at most $4h$ primes are removed.

## Fixed-size sampling

Let $\xi$ be a character of $G$ nontrivial on $K$. The conductor $f$ of its inducing primitive character $\chi$ divides $L'$ but cannot divide $m$, since otherwise $f\mid D_0$. If $\chi\notin\mathcal X$, then

$$
\left|\sum_{p\in\mathcal P'}\xi(p)\right|\le N\eta+4h\le2n\eta
$$

for large $Y$. Write $k=\min(r,n-r)$. A complementary subset changes the expected character value to its complex conjugate times a unit complex number. Its modulus is unchanged. Write $A_\xi$ for the character mean on uniform $r$-subsets. Then

$$
|A_\xi|=\binom nk^{-1}\left|[z^k]\prod_{p\in\mathcal P'}(1+z\xi(p))\right|.
$$

If $k\le n\eta^2$, take $|z|=k/(2n\eta)\le\eta/2$. Since $\log|1+w|\le\Re w+O(|w|^2)$ on $|w|\le1/2$, the logarithm of the modulus of the product is at most $k+O(n|z|^2)=O(k)$. Cauchy's coefficient inequality and $\binom nk\ge(n/k)^k$ give

$$
|A_\xi|\le (2\eta)^k e^{O(k)}\le \exp(-k\log Y/6000)
$$

for large $Y$. Thus $D|A_\xi|=o(1)$ uniformly by the assumed lower bound on $k$.

For $k>n\eta^2$ put $v=k/n\le1/2$. Independent sampling with probability $v$, conditioned on selecting exactly $k$ primes, gives a uniform subset. Hence

$$
|A_\xi|=
 \frac{\left|[z^k]\prod_{p\in\mathcal P'}(1-v+vz\xi(p))\right|}
 {\binom nk v^k(1-v)^{n-k}}.
$$

The denominator is the modal probability of a binomial variable of mean $k$, hence at least $1/(n+1)$. On $|z|=1$, the sum of $1-\Re(z\xi(p))$ is at least $n/2$. As $|1-v+vw|^2=1-2v(1-v)(1-\Re w)$ for $|w|=1$, the modulus of the product is at most $\exp(-nv(1-v)/2)\le e^{-k/4}$. Thus

$$
D|A_\xi|\le D(n+1)e^{-k/4}=o(1),
$$

since $n\eta^2\gg Y^{1-1/250-2/5000}$ and $\log D\le Y^{1/180}$. In both ranges the sum of $|A_\xi|$ over all nonexceptional characters nontrivial on $K$ is $o(1)$.

Independently choosing one element of each pair with equal probability gives the second factor

$$
B_\xi=\prod_{i=1}^h\frac{\xi(q_i)+\xi(q_i')}2.
$$

For exceptional characters use $|A_\xi|\le1$. Once $L'$ is fixed, distinct characters modulo $L'$ have distinct inducing primitive characters. Each agrees with its inducing character at all paired primes, which are units. Thus the sum of $|A_\xi B_\xi|$ over exceptional characters is bounded by the sum fixed in the reserve construction and is $o(1)$.

## Orthogonality and a consequence

Reduction from $G$ to the units modulo $D_0$ is onto by the Chinese remainder theorem. Exactly $[G:K]$ characters are trivial on $K$, and they factor through that reduction. For a compatible $b$, every one satisfies $\overline{\xi(b)}A_\xi B_\xi=1$, since all $r+h$ factors lie in the same class modulo $D_0$. Orthogonality gives the desired probability

$$
\frac{[G:K]+o(1)}{|G|}=\frac{1+o(1)}{|K|}.
$$

Multiplication by $2^h\binom nr$ gives the count. The error bounds are independent of $b$ and uniform over the full interval for $r$.

For example, let $T$ be a positive squarefree integer coprime to $L'$ and to all available primes in the pairs and $\mathcal P'$. Assume $p-1\mid L'$ for every $p\mid T$ and $Ta^{r+h}\equiv1\bmod D_0$. Taking $b=T^{-1}$ modulo $L'$ makes the product, after multiplication by $T$, squarefree, composite and congruent to one modulo $L'$. Every prime divisor minus one divides $L'$, so Korselt's criterion yields a Carmichael number. If disjointness is checked after selection, this conclusion still holds for each disjoint realization.

## Attribution

[Granville with Claude, proof of Proposition 1.4](https://arxiv.org/pdf/2612.25606v1#page=3) bounds a set of exceptional characters by a second moment and introduces auxiliary primes before applying character orthogonality. The argument here uses one choice per pair and a coefficient bound for fixed-size subsets to address exact lengths and arbitrary compatible targets. The uniform prime sum estimate is stated explicitly above so that this use can be checked separately from the counting argument.

## Appendix B. Feasible prime factor counts in each unit class

One congruence characterizes the possible quotas for each reduced residue class, with a specified product of prime factors dividing the modulus. We prove sufficiency uniformly for moduli bounded by any fixed power of the logarithm of the length.

### The criterion

Fix an integer $m\ge1$ and a squarefree divisor $B$ of $m$, allowing $B=1$. Prescribe a nonnegative integer $R_a$ for each unit class $a\bmod m$. We require

$$
(N,m)=B,\quad
 \#\{p\mid N:p\equiv a\bmod m\}=R_a,\quad
 R=\omega(B)+\sum_a R_a .
$$

Here and below $p,q$ denote primes. Thus $B$ is exactly the product of the prime factors of the squarefree number $N$ that divide $m$. Set $\lambda(1)=1$ for Carmichael's function and put

$$
D_0=\operatorname{lcm}\left((m,\lambda(B)),\ \{(a-1,m):R_a>0\}\right).
$$

The necessary congruence is

$$
B\prod_a a^{R_a}\equiv1\bmod D_0. \tag{Q}
$$

Indeed $\lambda(B)$ and every indicated $(a-1,m)$ divide $N-1$ by Korselt's criterion. In particular $(B,D_0)=1$ is necessary.

**Theorem.** For every fixed $K>0$ and all sufficiently large $R$, uniformly for $m\le(\log R)^K$, condition (Q) suffices. For fixed $t>1$ and feasible data the number $C$ of such Carmichael numbers up to $R^{tR}$ satisfies

$$
\log C=(t-1)R\log R+O_{K,t}(R\log\log R).
$$

The statement allows zero quotas and a single occupied class. For $m=1$ the existence assertion is already [Larsen and Wright, Theorem 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1). [Larsen, pp. 5–6](https://arxiv.org/pdf/2504.09056v2#page=5) treats the residue of the product without prescribing exact quotas. The analytic inputs for the present construction are stated in the local notes. We give the prime estimate for a variable modulus in the appendix.

### Completion with the original modulus

Here is the construction used for sufficiency. Allow $m\le(\log R)^K$ with $K>0$ fixed, choose a fixed $T>1$, and set

$$
d=K+4,\qquad y=R/(\log R)^d,\qquad
 u>\max(200,2T+2),\quad Y=y^u
$$

with $u$ fixed. For fixed $m$ alone one may use $d=3$. Use the prescribed classes throughout, without replacing them by lifts. Denote by $a_*$ a class of largest quota. Its quota is at least $(R-\omega(B))/\varphi(m)\gg R/(\log R)^K$.

For every occurring class consider all its primes $y<p\le Y$ with $P^+(p-1)\le y$, where $P^+$ is the largest prime factor with $P^+(1)=1$. Call this collection $\mathcal P_a$. Each collection contains at least $Y^{1-1/250}$ primes above $\sqrt Y$ for all large $R$. For every $m$ in this range use the prime estimate of [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) at fixed exponent $1/u$ and modulus at most a fixed power of $\log Y$.

Let $L$ be the least common multiple of $\lambda(B)$ and the predecessors of all these primes in all occurring classes. It has the three properties

$$
P^+(L)\le y,\qquad \log L\le\pi(y)\log Y=O_u(y),\qquad
 (L,m)=D_0 .
$$

For the first two, $\lambda(B)\le B\le m<y$, and each full power in the least common multiple is at most $Y$. The third identity follows by taking the gcd with $m$ prime power by prime power. In particular it is unnecessary to require $\lambda(B)\mid m$. A prime of $B$ cannot divide $L$ under (Q).

Apply the exact-length theorem of [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) to the pool in class $a_*$ above $\sqrt Y$. For every auxiliary prime $q$ in this class, $(q-1,m)=(a_*-1,m)\mid D_0$. Write

$$
h=\lceil12\log Y\rceil,\quad D=LY^{2h},\quad
 r=\lceil12(\log D+\log Y)\rceil,\quad l=r+h .
$$

Indeed $(\log Y)^2=o(y)$, $\log D=O_u(y)\le Y^{1/180}$, $m\le Y^{1/250}$ and $r$ is below half the pool size for large $R$. Fix the pairs and enlarged modulus $L'$ once. Then $(L',m)=D_0$, $(L',B)=1$, and there are only $O_u(\log R)$ prime factors of $L'$ above $y$ since each of the $2h$ added predecessors contributes at most $\log Y/\log y$ of them. We have $l=O_u(y)=o(R_{a_*})$.

Choose a core of $n_a=R_a-l\mathbf1_{a=a_*}$ distinct primes per class from $\mathcal P_a$ through $R^T$, excluding all divisors of $L'$. Let $F$ be their product. Its primes lie below $\sqrt Y$, independently of the completion pool and pairs. By (Q),

$$
(BF)^{-1}\equiv a_*^l\bmod D_0 .
$$

Thus the unit target $(BF)^{-1}\bmod L'$ is compatible, even if $a_*$ itself is not one modulo $D_0$. The product theorem supplies exactly $l$ distinct completing primes of this class, accounting for at most $O_u(y\log R)$ in the logarithm. All primes of the resulting product have predecessor dividing $L'$. The product is one modulo $L'$, squarefree and composite. Hence it is Carmichael, has the prescribed gcd and quotas, and determines its core uniquely.

### Counts

Take $T>t$ and $x=R^t/2$. Each occurring class supplies at least $x/(\log R)^{O_{K,t}(1)}$ admissible core primes in $(x/2,x]$ by the last conclusion of the appendix with fixed exponent $1/(2t)$. Indeed $x^{1/(2t)}<y$, and the short interval there lies above $x/2$. The exclusions from $L'$ are negligible. Every selection fits since the logarithmic margin from the factor $1/2$ in $x$ is of order $R$ while $\log B+l\log Y=o(R)$. With $N_a$ available primes, use $\binom{N_a}{n_a}\ge(N_a/n_a)^{n_a}$ for positive $n_a$ and $\sum n_a=R-O(\log m+y)$. This gives the lower bound with error $O_{K,t}(R\log\log R)$.

For the upper bound take $\sigma=1+1/\log R$ and use

$$
C\le R^{tR\sigma}R^{-R}\prod_p(1+Rp^{-\sigma}).
$$

The primes at most $R$ contribute $O(R)$ to the logarithm by $\pi(R)\ll R/\log R$. For the other primes partial summation gives $\sum_{p>R}p^{-\sigma}=O(1)$ by substitution $v=\log p/\log R$. This proves the upper bound.

### A larger cutoff with all free factors in one interval

Take fixed $K,A,J>0$ and keep $m\le(\log R)^K$. With $\log_j$ denoting the $j$th iterated logarithm, now put

$$
y=R/(\log R)^{K+4},\quad u=A\log_2 y/\log_3 y,\quad
 Y=y^u,\quad X_R=Y^R,\quad \xi=(\log Y)^{-J}.
$$

For data satisfying (Q) let $C^*$ count Carmichael numbers as above through $X_R$ with all prime factors outside $B$ in $((1-\xi)Y,Y]$. Uniformly,

$$
\log C^*=\log X_R-R\log R+O_{K,A,J}(R\log_2 R). \tag{G}
$$

In fact (B.3) below provides at least $Y(\log Y)^{-O_{K,A,J}(1)}$ primes with $y$-smooth predecessors in each required class in this interval. Form $L$ from their predecessors and $\lambda(B)$ as before. Split the pool of the largest quota into two sets differing in size by at most one. Reserve one for the product theorem. The pairs can also be taken in this interval. To see this, in the pairing argument use just the primes of this class in the interval as candidates for pairs. Their number is asymptotic to $\xi Y/(\varphi(m)\log Y)$ by the prime number theorem with its classical error and the nonprincipal character bound in the first part. For every exceptional character the twisted sum over this interval remains $O(Y^{95/96}(\log Y+\log D))$ by orthogonality, giving a mean of $o(1)$. Thus the estimate for sampling pairs and the negligible collision probability persist. Keep the full interval above $\sqrt Y$ in the second moment bound.

Now $\log D=O(uy+(\log Y)^2)\le Y^{1/180}$ and $(\log Y)^2=o(y)$. With the previous choices of $r,h,l$ we have $l=O(uy)=o(R_{a_*})$. Exclude all paired primes and divisors of $L'$ from the core choices. This costs at most $2h+O(\log D)$ primes. Take each core from the unreserved sets, then complete it as before. The core is recoverable by the partition and the fixed list of pairs. The cutoff holds because $B\le Y^{\omega(B)}$. The binomial lower bound gives (G), since $(l+\omega(B))\log Y=o(R)$. For the upper bound ignore the residue restrictions and use

$$
C^*\le\frac{X_R}{R!}\left(\sum_{p\le X_R}\frac1p\right)^R ,
$$

together with Mertens' theorem and Stirling's formula.

### Prime supply for growing moduli

For completeness we include the prime estimate from [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019). In this appendix the symbols are local. Write $\log_j$ for the $j$th iterate of the natural logarithm. For fixed $A,B,J>0$ let $y\to\infty$, $u=A\log_2 y/\log_3 y$, $Y=y^u$, $\xi=(\log Y)^{-J}$, $1\le m\le(\log Y)^B$ and $(a,m)=1$. We use [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2) for a multiplicative function bounded by the divisor weight below.
Put $T=\log Y$. We will prove that

$$
N=\#\{p\in((1-\xi)Y,Y]:p\equiv a\bmod m,\ P^+(p-1)\le y\}
 \ge YT^{-O_{A,B,J}(1)} . \tag{B.3}
$$

Here $p$ is prime and $P^+(v)$ is the largest prime factor with $P^+(1)=1$. Choose an integer $C>2(A+B+J)$ and then small fixed $\eta,\delta>0$ so that $\delta<1/8$ and

$$
A_0+B+J<C(1/2-\eta),\qquad A_0=A/(1-\delta).
$$

Let $d_C(v)$ count ordered factorizations into $C$ positive integers. Set $f(v)=d_C(v)\mathbf1_{P^+(v)\le y}$ and $w=T^F$, where $F$ is sufficiently large in terms of $C,B$. Use the presieved weight

$$
\Lambda_w(n)=\prod_{q\le w}\frac{q}{q-1}\mathbf1_{q\nmid n}
$$

with the product over primes. Write $\mathcal I=((1-\xi)Y,Y]$. Subtract Hughes's comparisons at the two endpoints, with shift $-1$ at each, to obtain

$$
\sum_{\substack{p\in\mathcal I\\p\equiv a\bmod m}}(\log p) f(p-1)
 =
 \sum_{\substack{n\in\mathcal I\\n\equiv a\bmod m}}\Lambda_w(n) f(n-1)
 +O_{A,B,J}(YT^{C(1/2+\eta)-1+o(1)}).
 \tag{B.4}
$$

We give the uniformity details. Put $g=(a-1,m)$, $M_0=m/g$, $b=(a-1)/g$. The indicator $v\equiv a-1\bmod m$ is

$$
\frac{\mathbf1_{g\mid v}}{\varphi(M_0)}
 \sum_{\chi\bmod M_0}\overline{\chi(b)}\chi(v/g),
$$

interpreted as zero for $g\nmid v$. This includes $M_0=1$. At $q^e\parallel g$ the required local factor on $v_q(v)=j$ is zero for $j<e$ and $\chi(q^{j-e})$ otherwise. If this factor is $H(j)$, write $H=(H+\mathbf1_{\{0\}})-\mathbf1_{\{0\}}$. Both summands before subtraction have modulus at most one and equal one at zero. Expanding at every $q\mid g$ expresses the indicator as a linear combination of multiplicative functions bounded by one with total coefficient norm at most $2^{\omega(g)}=T^{o(1)}$. This follows from $\omega(g)!\le g\le T^B$. Multiplying each function by $f$ allows the majorant $d_C$ in Theorem 5. In both comparisons keep exactly the same $y,f,w$ and residue indicator. The two logarithms are asymptotic to $T$, so choosing $F$ strictly above the required lower exponent makes $w$ admissible at both endpoints. These facts prove (B.4).

### A lower bound in the presieved model

Let $j=\lceil u/(1-\delta)\rceil$ and $d=(u-1/2)/j$. Choose an ordered list of $j$ primes $q_i$, allowing repetitions, so that

$$
\left|\sum_{i=1}^k\frac{\log q_i}{\log y}-kd\right|\le\delta/4
 \quad(1\le k\le j).
$$

At every stage the permitted exponent interval has length $\delta/2$ and lies in $[1-2\delta,1]$ for large $y$, because $d\to1-\delta$. Mertens' theorem bounds the sum of reciprocals over that interval below by some fixed $c_\delta>0$. With $Q=\prod_i q_i$, summing over ordered lists gives

$$
y^{u-3/4}\le Q\le y^{u-1/4},\qquad
 \sum_{\rm lists}1/Q\ge c_\delta^j.
$$

Choose any $v_2,\ldots,v_C\le y^{1/(10C)}$ coprime to $m$. Write $M=Q\prod_{i=2}^C v_i$ and $V=(Y-1)/M$. Thus $y^{3/20}\ll V\le y^{3/4}$, and $(M,m)=1$ since $q_i>y^{3/4}>m$. We require $1\le v_1\le V$ with $1+Mv_1\in\mathcal I$ and $n=1+Mv_1\equiv a\bmod m$. Uniformly,

$$
\sum_{v_1}\Lambda_w(1+Mv_1)\gg \xi V/m. \tag{B.5}
$$

Indeed $v_1$ lies in one class modulo $m$. Each $q\le w$ with $q\nmid mM$ excludes one further class modulo $q$. Other primes in the sieve are harmless. By the Chinese remainder theorem a selection with product $d'$ has $\xi Y/(Mmd')+O(1)$ solutions. Use the lower Bonferroni sum through the first odd integer $k\ge50\log_2 w$. The full product over the selected sieve primes is at least $\prod_{q\le w}(1-1/q)\gg1/\log w$. Its difference from the truncated sum is at most

$$
\frac{(\sum_{q\le w}1/q)^{k+1}}{(k+1)!}=o(1/\log w),
$$

by Mertens' theorem and Stirling's inequality. The rounding cost before normalization is $O((1+w)^k)=y^{o(1)}=o(\xi V/(m\log w))$. Multiplying by the normalizing product proves (B.5).

For $Z=y^{1/(10C)}$, inclusion-exclusion and the harmonic sum give

$$
\sum_{\substack{v\le Z\\(v,m)=1}}\frac1v
 =\frac{\varphi(m)}m\left(\log Z+\gamma+\sum_{q\mid m}\frac{\log q}{q-1}\right)
 +O(2^{\omega(m)}/Z)\ge T^{1-o(1)} .
$$

Here $\gamma$ is Euler's constant. Use $m/\varphi(m)\ll1+\log(2m)$ and $\log Z=T/(10Cu)=T^{1-o(1)}$. For a fixed $n$ counted by (B.5) the multiset of its predecessor's prime factors exceeding $y^{3/4}$ is exactly that of the $q_i$. The list has at most $j!$ orders, and the residual $C$-tuple has at most $d_C(n-1)$ choices by multiplying its first entry by $Q$. Every such $n-1$ is $y$-smooth. Consequently the model sum in (B.4) is bounded below by a constant times

$$
\frac{\xi Y}{m}\frac{c_\delta^j}{j!}T^{C-1-o(1)}
 \ge Y T^{C-1-B-J-A_0-o(1)} ,
$$

since $\log(j!)=(A_0+o(1))\log T$. This dominates the comparison error.

For positive integers $k$, $\sum_{n\le x}d_k(n)\le x(1+\log x)^{k-1}$ by summing over the first $k-1$ factors. Also $d_C^2\le d_{C^2}$ pointwise. At each prime, two ordered lists of $C$ exponents with equal total are the row and column sums of a nonnegative integral $C$ by $C$ matrix. Such a matrix can be made by matching the individual units in order, and its margins recover the lists. Applying Cauchy–Schwarz, the square of the weighted prime sum on $\mathcal I$ is at most $NT^2Y(1+T)^{C^2-1}$. This proves (B.3). The prime estimate uses only $y\to\infty$, $Y=y^u$, $m\le T^B$. Thus for any fixed $\sigma>0$, it also supplies at least $x(\log x)^{-O_{B,J}(1)}$ primes $p$ in $((1-(\log x)^{-J})x,x]$ in each reduced class modulo $m\le(\log x)^B$ with $P^+(p-1)\le x^\sigma$. Indeed take $A=1$ and solve $x=y^{\log_2 y/\log_3 y}$ for large $y$, possible by eventual increase and continuity. Then $y=x^{o(1)}$.
