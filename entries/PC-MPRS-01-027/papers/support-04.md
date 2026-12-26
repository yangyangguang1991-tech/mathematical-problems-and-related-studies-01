# Character bounds for fixed-length divisors under square-unit conditions

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-027](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-027) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We bound the multiplicity of a nonidentity character value among translated divisors subject to a square condition at every coordinate. For each odd prime order, one error function works for all the characters and values at once. We give its mean bound uniformly over an interval of divisor lengths.

## Statement

Use the prime set $Q$ of [PC-MPRS-01-042](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-042) with $j=1$,

$$
\theta=0.140,\quad \rho=0.030,\quad \sigma=0.034,\qquad
 0.164<\tau<\alpha<1/6.
$$

The inequalities in that theorem hold. Permit a bounded number of deletions and write $s=|Q|$, $L=\prod Q$, $F=(\mathbb Z/L\mathbb Z)^\times$ and $G=F^2$. Fix $0<\eta<1/4$. Let $h$ be an integer with $\eta s\le h\le(1/2-\eta)s$. Set

$$
w=s-h,\qquad D=\{d\mid L:\omega(d)=w\},\qquad M=\binom sh2^{-h}.
$$

For an odd prime $\ell\mid |G|$, put $J=\{q\in Q:\ell\mid q-1\}$. There is a nonnegative function $e_J$ on $F$ such that

$$
\mathbb E_{k\in F}e_J(k)\ll_\eta M\sqrt{s/y}
$$

for uniform $k$, and for each $k\in F$, every character $\chi$ of order $\ell$ on $G$ and every $z\ne1$,

$$
\#\{d\in D:1+dk\in G,\ \chi(1+dk)=z\}\le M/\ell+e_J(k).
$$

The estimate thus applies to any subset subsequently selected by a primality condition. The restriction on $z$ matters because including a prime in $d$ forces the translated coordinate to equal one. See [Larsen and Wright, p. 6](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=6) for the related coset question and [PC-MPRS-01-029](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-029) for the conditional distribution used below.

## Conditioning on the coordinates supporting the character

Write $P_T=\prod_{q\in T}q$. Partition $D$ into cells $C$ by the missing coordinates $B=\{q\in J:q\nmid d\}$ and the unit residue $d\bmod P_B$. Put $j'=|J|\le y^\rho$, $b=|B|$. By (4) in the local conditional distribution note,

$$
|C|=(1+O(\Delta))\binom{s-j'}{h-b}/\varphi(P_B),
 \qquad \Delta=\exp(-c y^{\tau-\sigma}).
$$

Indeed both $w$ and $s-w$ have order $s$ and $\tau>2\sigma$. Imposing the membership pattern one coordinate at a time costs a conditional probability at least $\eta/2$ per coordinate for large $y$. Consequently $|C|/|D|\ge(\eta/(2y))^{j'}/2$.

For fixed $k$ let $I_C$ be the common indicator on $C$ of the square-unit conditions at the coordinates in $J$, and let $F_C$ count the elements of $C$ satisfying the conditions outside $J$. Define $A_C=|C|2^{-h+b}$. The coordinates of uniform $k$ are independent. At a missing coordinate $q$, $1+dk_q$ runs through all residues except one, so its success probability is $a_q=(q-3)/(2(q-1))$. At a present coordinate success is automatic. Thus $\mathbb E F_C=(1+O(s/y))A_C$.

For $d,d'\in C$ compare their joint success probability outside $J$ with the product of the marginals. At $q\mid dd'$ the ratio is one. If both miss $q$ and are equal modulo $q$, the ratio is $1/a_q$. Otherwise, when both miss $q$, let $\xi$ be the quadratic character of this coordinate extended by zero. A square-unit indicator is bounded by $(1+\xi)/2$. The joint probability is at most

$$
\frac{\sum_{x\ne0}(1+\xi(1+dx))(1+\xi(1+d'x))}{4(q-1)}
 =\frac{q-4-\xi(dd')}{4(q-1)}\le\frac{q-3}{4(q-1)} .
$$

Indeed the sum of the product of the two characters over the entire field is $-\xi(dd')$ by the fractional linear substitution $(1+dx)/(1+d'x)$, which omits $d/d'$ off its pole. The term at zero must then be removed. Dividing by $a_q^2$ gives a ratio at most $(q-1)/(q-3)$. Let $V$ count simultaneous omissions with equal residue outside $J$. For independent uniform $d,d'\in C$ these estimates give

$$
\mathbb E_k F_C^2\le (1+O(s/y))A_C^2\,\mathbb E_{C\times C}2^V . \tag{1}
$$

## Controlling collisions

Expand $2^V$ over subsets $T\subseteq Q\setminus J$ of the colliding coordinates, with $t=|T|$. The empty set contributes one. Put $\nu=0.032$. For $1\le t\le y^\nu$, the set $J\cup T$ has size at most $\lfloor y^\sigma\rfloor$ for large $y$. Given the pattern of omission of all of $T$, the cell fixes the residues modulo $P_B$ and the conditional law modulo $P_T$ has point probabilities at most $2/\varphi(P_T)$. This follows by applying (4) of the distribution note to $J\cup T$ and dividing the joint estimate by its sum over the unit residues modulo $P_T$. If the omission event is empty its contribution is zero. Hence this part contributes at most

$$
2\left(\prod_{q\in Q}(1+1/(q-1))-1\right)=O(s/y).
$$

For $y^\nu<t\le h$, first use two independent uniform elements of $D$ without conditioning on the cell. Each misses $T$ with probability $\binom ht/\binom st$. Conditional on both missing $T$, fix $d'$ and mark $t$ uniformly chosen factors in $d$. Reveal its unmarked factors. The marked set is then uniform among the $t$-subsets of $s-t-(w-t)=h$ possible primes, because every allowed marked set has the same probability before revealing the unmarked set. Congruence with $d'$ modulo $P_T$ requires the marked product to lie in one unit class. These products are distinct and at most $y^t$, whereas $P_T>(y/2)^t$. At most $2^t$ choices lie in any one class. Summing over $T$ gives an upper bound

$$
\binom st\left(\frac{\binom ht}{\binom st}\right)^2
 \frac{2^t}{\binom ht}\le (2h/s)^t\le(1-2\eta)^t .
$$

Restoring both cell conditions costs at most $4(2y/\eta)^{2j'}$. Since $\nu>\rho$, the sum over this range is $o(s/y)$. Larger $t$ are impossible. Equation (1) gives $\operatorname{Var} F_C\ll_\eta(s/y)A_C^2$, hence $\mathbb E|F_C-A_C|\ll_\eta A_C\sqrt{s/y}$.

## One error for every target

Define $E_J=\sum_C I_C|F_C-A_C|$. Independence of the inside and outside coordinates and $\mathbb E I_C\le2^{-b}$ imply

$$
\mathbb E E_J\ll_\eta\sqrt{s/y}\sum_C 2^{-b} A_C=M\,O_\eta(\sqrt{s/y}).
$$

The nontrivial coordinates of $\chi$ form a subset of $J$, so on a cell passing the internal test the internal character value is fixed. Replace $F_C$ by $A_C$ at cost at most $E_J$. For a fixed pattern $B$, the inside coordinates at present primes are one. If none of the missing coordinates supports $\chi$, the value cannot be $z\ne1$. Otherwise fix one missing active coordinate $q$. Each prescribed character value has $(q-1)/(2\ell)$ preimages among the nonzero squares there. Removing one as a possible translated residue can only decrease this number. The other missing coordinates have admissible fractions at most $1/2$ each. Thus the fraction of admissible unit residues of $d\bmod P_B$ for this target is at most $2^{-b}/\ell$. Using the uniform cell estimate and summing the patterns gives at most $(1+O(\Delta))M/\ell$. Taking $e_J=E_J+C_1M\Delta$ for a sufficiently large fixed $C_1$ proves the assertion.
