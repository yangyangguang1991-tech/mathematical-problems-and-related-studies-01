# Smith factors of rectangular Hilbert matrices on an arithmetic progression

Yang-Guang Yang · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544)

Mathematical Problems and Related Studies, Volume I · [PC-MPRS-01-089](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-089) · v1.0.0

[Local article](../papers/manuscript.pdf) · [Exact calculation](verify089.py) · [Expected output](expected.txt)

**Abstract.** For a rectangular matrix with entries $1/(a+d(i+j))$, we compute every rational Smith factor as a quotient involving two least common multiples. At fixed $M+N$, shortening the smaller side removes final factors and leaves the others unchanged. The calculation allows denominators of either sign and includes a reduction for noncoprime parameters.

## 1. The formula

Take positive dimensions $M,N$ and integers $a,d$ with $d>0$. Suppose $a+dh\ne0$ for $0\le h\le M+N-2$. Put
$$
H_{ij}=\frac{1}{a+d(i+j)},\qquad 0\le i<M,\quad 0\le j<N.
$$
For any positive common denominator $D$, divide the positive Smith factors of $DH$ over the integers by $D$. This prescription is independent of $D$, since a further scaling multiplies each factor by the same scalar and two denominators have a common multiple. Write the resulting factors as $s_k$ in divisibility order. For positive $b$, write $b_{(d)}$ for its largest divisor supported on primes dividing $d$ and $b_{(d')}$ for $b/b_{(d)}$.

**Theorem.** Suppose first that $\gcd(a,d)=1$. For $1\le k\le\min(M,N)$ define
$$
L_k=\mathop{\rm lcm}_{k\le h\le M+N-k} h,\qquad
T_k=\mathop{\rm lcm}_{k-1\le h\le M+N-k-1}|a+dh|.
$$
Then
$$
s_k=\frac{d^{2(k-1)}\bigl(((k-1)!)_{(d)}\bigr)^2}
{\mathop{\rm lcm}\bigl((L_k)_{(d')},T_k\bigr)}. \tag{1}
$$
For general $g=\gcd(a,d)$ use the right side with $a/g,d/g$ and divide the result by $g$.

**Corollary.** At fixed $M+N$ and fixed parameters, every shorter list is a prefix of every longer one. For instance, at $(a,d)=(-7,3)$ the shape $3$ by $5$ gives $1/3080,9/40,81/20$. The shape $2$ by $6$ gives just the first two.

## 2. Determinants and local minima

Transposition lets us assume $M\le N$. The assertion about $g$ follows by scalar multiplication, so take coprime parameters. For a prime $p$, put $e_0=0$ and let $e_k$ be the minimum $p$-adic valuation of a minor of order $k$. The determinantal divisor formula after clearing denominators gives $v_p(s_k)=e_k-e_{k-1}$. For increasing index sets $I,J$ of size $k$, the Cauchy identity gives
$$
\det H_{I,J}=
\frac{d^{k(k-1)}\prod_{i<i'\in I}(i'-i)\prod_{j<j'\in J}(j'-j)}
{\prod_{i\in I,\,j\in J}(a+d(i+j))}. \tag{2}
$$
In particular the rank is $M$. For $p\mid d$, every denominator is a unit. Each Vandermonde product is divisible by $\prod_{h=0}^{k-1}h!$, since division by this product gives a determinant of integer binomial coefficients with column polynomials $\binom{x}{h}$. Consecutive indices attain equality in both products. Taking differences gives $2(k-1)v_p(d)+2v_p((k-1)!)$, as in (1).

Fix $p\nmid d$. At level $t\ge1$ put $Q=p^t$, and let $u=-a/d$ modulo $Q$. Use the two lists of residues
$$
A=(i)_{0\le i<M},\qquad B=(u-j)_{0\le j<N}.
$$
Write $A_c,B_c$ for the multiplicities of $c$ and $x_c,y_c$ for the multiplicities restricted to $I,J$. Put $m_t=\sum_c\min(A_c,B_c)$. The level contributes to the valuation in (2) the quantity
$$
\sum_c\left(\binom{x_c}{2}+\binom{y_c}{2}-x_cy_c\right)
=\frac12\sum_c(x_c-y_c)^2-k\ \ge\ -\min(k,m_t). \tag{3}
$$
Indeed $z^2\ge |z|$ for integers and $\sum_c|x_c-y_c|=2k-2\sum_c\min(x_c,y_c)$.

## 3. Simultaneous attainment

Start at a level with $Q$ larger than every $|a+dh|$ in the matrix, so that no cross pair agrees. Descend one level at a time, matching as many remaining opposite indices as possible within each residue. Include modulus one at level zero. At every level, after matching, each residue has unused indices of at most one side. Within that residue the number matched so far is exactly $\min(A_c,B_c)$ because earlier pairs stay together under reduction. Hence exactly $m_t$ pairs have been made at or above level $t$. The process ends with $M$ pairs.

Select the first $k$ pairs in order of creation, breaking ties arbitrarily. If $k\le m_t$, every selected pair agrees at level $t$ and (3) is an equality. If $k>m_t$, necessarily $\lfloor M/Q\rfloor=\lfloor N/Q\rfloor$. Otherwise each $B_c$ would be at least every $A_c$, giving $m_t=M$. With equal quotients the counts differ by at most one in every residue. After the $m_t$ internal pairs, each residue supplies at most one more index to the selection. Thus exactly $2(k-m_t)$ residues have absolute difference one and all others have difference zero. This proves equality again. The same selection works at all levels, whence
$$
e_k=-\sum_{t\ge1}\min(k,m_t),\qquad
v_p(s_k)=-\#\{t\ge1:m_t\ge k\}. \tag{4}
$$

## 4. Computing the capacity

We claim that $m_t\ge k$ exactly when $Q$ divides some integer in $[k,M+N-k]$ or some $a+dh$ with $k-1\le h\le M+N-k-1$. In the unequal quotient case, $m_t=M$ and $(M,N]$ contains a multiple of $Q$, so the assertion holds.

Otherwise write $M=bQ+r$, $N=bQ+s$, $0\le r\le s<Q$. After deleting $b$ copies of every residue from both lists, the excess sets are cyclic integer intervals of lengths $r,s$ starting at $0,\Delta$, respectively, where $0\le\Delta<Q$ represents $u-(N-1)$. Write $\operatorname{dist}_Q(x,J)=\min_{j\in J\cap\mathbb Z,\,z\in\mathbb Z}|x-j-zQ|$. Then
$$
M-m_t=\min\{r,Q-s,\operatorname{dist}_Q(\Delta,[-(s-r),0])\}. \tag{5}
$$
Indeed with $w_+=\max(w,0)$ the overlap is $(r-\Delta)_++\min(r,(\Delta+s-Q)_+)$. Subtracting from $r$ gives $\min\{r,Q-s,\Delta,(Q-s+r-\Delta)_+\}$, which is (5), including the case $r=0$.

Put $h_0=M-k$. The interval $[k,M+N-k]=[M-h_0,N+h_0]$ contains a multiple of $Q$ precisely if $\min(r,Q-s)\le h_0$. The distance term in (5) is at most $h_0$ precisely when $u$ has a representative in $[M-1-h_0,N-1+h_0]$, since $s-r=N-M$. This is the progression test in the claim. Consequently the number of qualifying levels in (4) is the larger of $v_p(L_k)$ and $v_p(T_k)$. Combining the two prime cases proves (1).

## 5. Scope and attribution

The determinant identity is classical. See [Berg, Theorem 4.1 and equation (37)](https://arxiv.org/pdf/math/0609283v1#page=11) for the generalized Hilbert setting. The coprime square determinant numerator and the local calculation at primes dividing the step occur in [research notes by seanm27lol](https://github.com/seanm27lol/left-to-solve-research/blob/1d51d9a54ca13ca6e694c7e6010a115b2132f6e8/notes/06-own.md#L104-L140). The matching method has a precedent in the ordinary Hilbert case. See [TrureTuring, NestedResidueMatching](https://github.com/the-omega-institute/trureturing/blob/687878cf845802aba2692eeb304cb960d1306431/D5/S3/Arith/Lattices/HilbertSmith/NestedResidueMatching.lean#L355).

The [history of A122251, submission 6](https://oeis.org/history?seq=A122251) records a determinant proof by Hisataka Sakakibra for coprime positive parameters. To see its scope, take $M=N=n+1$, write $n=bQ+c$ and put $S=\{0,\ldots,c\}$. For $p\nmid d$ the count of denominator factors at level $Q$ exceeds the combined Vandermonde count by $bQ+|S\cap(u-S)|$, obtained by expanding the counts $b+1_S$. Hence the reduced determinant numerator is
$$
d^{n(n+1)}\prod_{j=1}^n\bigl((j!)_{(d)}\bigr)^2.
$$
This attribution concerns the determinant. The [companion paper](../papers/manuscript.pdf) treats individual factors for square matrices. The extension here evaluates the two unequal residue intervals and obtains the rectangular prefix property. No priority claim is made.

## 6. Reproducibility

Run `python -B verify089.py` with Python 3.10 or later. The [program](verify089.py) clears denominators and evaluates every nonempty square minor by fraction-free elimination in 3,225 test matrices, including negative and mixed signs, transposed shapes and common divisors. It compares successive gcd ratios with (1) and tests the square determinant numerator separately through $n=15$. The [expected output](expected.txt) records the counts and examples.
