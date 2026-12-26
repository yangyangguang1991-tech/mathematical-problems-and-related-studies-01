# An auxiliary product of primes with prescribed residues

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-047](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-047) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This construction uses the odd-order argument in [Daniel Larsen, Lemma 18](https://arxiv.org/pdf/2504.09056v2#page=50). That lemma gives an odd-order condition on the ratio of a product to the prescribed class. Here the product realizes the class itself. We also specify the number of factors and require each to be 3 modulo 8.

## Statement

Let $G$ be a positive odd integer, $24\mid q$, $\operatorname{rad}(G)\mid q$ and $b$ a unit modulo $q$. Assume

$$
 b\equiv3^e\pmod8,\qquad b\equiv(-1)^e\pmod3,\qquad e\in\{0,1\}.
$$

Fix $H\ge G$. For every fixed $L\ge3$ of parity $e$, there are $L$ distinct primes $p>H$ of product $P$ such that

$$
 p\equiv3\pmod8\quad(p\mid P),\qquad P\equiv b\pmod q,\qquad
 D=\lambda(P)/2,\qquad \gcd(D,q)=1,
$$

and $GP$ is a unit of odd order modulo $D$. Here $\lambda$ denotes the Carmichael function. The choice $L=4-e$ always works. The same assertion holds for $L=2$ when $e=0$ and $G>1$. There is no upper restriction on $v_2(q)$.

## 1. The earlier factors

Write $b$ as a product of $L$ units $b_i$ modulo $q$, each 3 modulo 8 and $-1$ modulo 3, with $\gcd(b_i-1,q)=2$. For the full power of 2 in $q$ take $L-1$ copies of 3 and solve for the last factor. Its residue modulo 8 is 3. For the power of 3 use $L-1$ copies of $-1$ and solve for the last. For each prime power $\ell^a\parallel q$ with $\ell\ge5$, take $L-2$ copies of $-1$ and write the remaining target $v$ as $z(v/z)$ with $z\bmod\ell$ outside $0,1,v$. Combine by the Chinese remainder theorem. The condition on $\gcd(b_i-1,q)$ concerns the individual factors.

Select the first $L-2$ primes successively. Let $C$ be the product chosen so far and $D_c$ the least common multiple of their half-predecessors $(p-1)/2$, initially both one. Maintain

$$
 \gcd(D_c,qGC)=\gcd(D_c,GC+1)=1.
$$

For the next prime $s$ impose $b_i$ modulo $q$. At each $\ell\mid D_c$ avoid $0,1,-(GC)^{-1}\bmod\ell$. These primes are at least five by the invariant. At any remaining odd prime dividing $GC(GC+1)$ outside $qD_c$ take $-1$. These are compatible reduced classes, so Dirichlet's theorem gives arbitrarily large $s$. Choose it above $H$ and every previous choice. Then $(s-1)/2$ is odd and coprime to $qD_cGC(GC+1)$. Since $GCs+1\equiv GC+1$ modulo $(s-1)/2$, the invariants persist after adjoining $s$.

Now fix $A=GC$. We have $A>1$ even in the permitted two-factor case. Define

$$
 Q=\operatorname{lcm}\left(q,D_c,\prod_{\substack{\ell\mid A(A-1)\\\ell\ {\rm odd\ prime}}}\ell\right).
$$

In particular $Q$ retains all prime powers of $q$ and $D_c$. Prescribe $b_{L-1}\bmod q$, $-1\bmod D_c$ and $-1$ at the extra primes outside $qD_c$. The resulting class $b'$ satisfies $\gcd(b',Q)=1$ and $\gcd(b'-1,Q)=2$.

## 2. Candidates for the penultimate prime

Use Section 1 of the accompanying note [Sieve estimates for the two auxiliary primes](support-12.md). For large $y$ obtain a set $\mathcal T$ of primes $t\equiv b'\bmod Q$ larger than $H$ and all previously fixed primes. With positive fixed $c,C_1$ we have

$$
 J=|\mathcal T|\ge\exp(cy/\log y),\quad t\le\exp(C_1y),\qquad
 D_t=\operatorname{lcm}_{t\in\mathcal T}\big((t-1)/2\big),\quad
 \log D_t=O(y),\quad\gcd(D_t,Q)=1.
$$

The set and its entire least common multiple are fixed before the last prime is chosen.

## 3. A character estimate for the last modulus

Let $X=\exp(\exp y)$ and let $\mathcal T$ be any fixed set for each $y$ of odd primes at most $\exp(Cy)$, with $J=|\mathcal T|\ge\exp(cy/\log y)$. In this section alone $A$ denotes a saving exponent. Fix $c,C,\delta,A>0$, an integer $T\ge1$ and $0<\eta<1$. Among squarefree $d\le X$ whose prime factors are at least $X^\delta$, at most $O(X/(\log X)^A)$ have a nonprincipal character $\chi\bmod d$ of order dividing $2^T$ such that

$$
 \left|\sum_{t\in\mathcal T}\chi(t)\right|\ge\eta J.
$$

Take $h=2^i$ with $1\le i\le T$. For a set $\mathcal M$ of distinct odd squarefree numbers at most $U$ and $|w_m|\le1$, [Lamzouri, Lemma 2.6 and Remark 2.7](https://arxiv.org/pdf/1503.07196#page=8), citing Elliott, give

$$
 \sum_{\substack{F\le\ell<2F\\ \ell\ {\rm prime}}}
 \sum_{\substack{\psi\bmod\ell\\ \operatorname{ord}\psi=h}}
 \left|\sum_{m\in\mathcal M}w_m\psi(m)\right|^2
 \ll_h F|\mathcal M|+U^h F^{1-2/(h+1)}|\mathcal M|^2.
$$

Use the prime bound $2F$ in the lemma. For $m\ne m'$ an odd prime divides exactly one of $m,m'$. It is unramified in $\mathbb Q(\zeta_h)$, so a valuation of $m(m')^{h-1}$ is either $1$ or $h-1$ there. This precludes an $h$th power. Hence only diagonal pairs enter the first term. This application uses the stated lemma in Lamzouri. It does not require separate inspection of Elliott's original proof.

Take $k=\lceil C_0\log y\rceil$ and use as $\mathcal M$ all products of $k$ distinct primes of $\mathcal T$. Then $|\mathcal M|=\binom Jk$ and $U=\exp(Cky)$ suffices. For an exceptional character, expand its original sum to the $k$th power. The tuples with repeated factors number at most $\binom k2J^{k-1}=o(\eta^kJ^k)$. Dividing the remaining ordered sum by $k!$ gives

$$
 \left|\sum_{m\in\mathcal M}\chi(m)\right|\ge
 \frac{\eta^k J^k}{2k!}\ge \eta^k|\mathcal M|/2 .
$$

For each exception choose a nonprincipal component $\psi\bmod\ell$, and write $d=j\ell$, $\chi=\chi_j\psi$. Group $\ell$ dyadically with $F\le\ell<2F$, so $F\ge X^\delta/2$. Fix $j\le X/F$, $\chi_j$ and $h=\operatorname{ord}\psi$, and apply the second moment with $w_m=\chi_j(m)$. Each eligible $j$ has at most $\lfloor1/\delta\rfloor$ prime factors. At each factor its cyclic character group has at most $2^T$ characters killed by $2^T$. Thus the number of choices for $\chi_j$ is bounded in terms of $\delta,T$. Divide by the square of the lower bound and sum over all groups. The exception count is at most

$$
 \ll_{\delta,T} X\log X\,\eta^{-2k}
 \left(\frac{1}{|\mathcal M|}+U^{2^T} X^{-2\delta/(2^T+1)}\right).
$$

Here $U^{2^T}=X^{o(1)}$, $\log|\mathcal M|\ge k\log(J/k)\ge(cC_0-o(1))y$ and $\eta^{-2k}=\exp(o(y))$. Choose $cC_0>A+3$ to finish.

## 4. Selecting the final pair

Return to $A=GC$. Take $X=\exp(\exp y)$ and $B=qD_cD_t$. The three factors are pairwise coprime. Prescribe the following class $a$ modulo $B$ for the last prime $s$.

$$
 a\equiv b_L\pmod q,\qquad
 a\equiv-A^{-1}\pmod{D_c},\qquad
 a\equiv A^{-1}\pmod{D_t}.
$$

The earlier invariants and $\gcd(D_t,A(A-1))=1$ give $\gcd(a,B)=1$ and $\gcd(a-1,B)=2$. We have $8\mid B$ and $B\le(\log X)^{C_2}$ for fixed $C_2$. By Section 2 of the sieve note, for some absolute $\delta>0$ and integer $T\ge1$, at least $\gg X/(B\log^2 X)$ primes $X<s\le2X$ in this class have $d=(s-1)/2$ squarefree with every prime $\ell\mid d$ satisfying $\ell\ge X^\delta$ and $v_2(\ell-1)<T$.

Set $K=2^{T\lceil1/\delta\rceil}$ and $\eta=1/(2K)$. Apply Section 3 with saving exponent $C_2+4$. Since $s\mapsto d$ is injective, some such $s$ has

$$
 \left|\sum_{t\in\mathcal T}\chi(t)\right|<\eta J
$$

for every nonprincipal character modulo $d$ killed by $2^T$. Every $At$ is coprime to $d$ since $At<X^\delta$ for large $y$. The 2-primary component of the unit group modulo $d$ has size at most $K$ and exponent dividing $2^T$. Thus the characters killed by $2^T$ are exactly those trivial on the subgroup of odd order. In the character sum over $At$ the principal term contributes $J$, and the remaining terms have total absolute value at most $(K-1)\eta J<J$. Orthogonality gives a $t\in\mathcal T$ with $At$ of odd order modulo $d$.

For $P=Cts$ we have

$$
 GP=Ats\equiv1\pmod{D_c},\qquad
 GP\equiv1\pmod{(t-1)/2},\qquad
 GP\equiv At\pmod d .
$$

The first congruence uses $t\equiv-1\bmod D_c$. The second uses $t\equiv1\bmod (t-1)/2$ and $s\equiv A^{-1}\bmod D_t$. It is needed only modulo the selected half-predecessor. The least common multiple of these three moduli is $\lambda(P)/2$. All three are coprime to $q$, the last because $\gcd(a-1,B)=2$ and $s\equiv3\bmod8$. Odd order on each implies odd order on their least common multiple. The prescribed classes give $P\equiv b\bmod q$ and $s>\max\mathcal T$ ensures distinctness.
