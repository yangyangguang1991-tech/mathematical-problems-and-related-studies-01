# Repetition and simultaneous rational approximation

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-062](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-062) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The word [A008904](https://oeis.org/A008904) starts at $0!$. Its critical exponent is three and its Diophantine exponent is two. This note proves both facts. It also gives a finite matrix certificate for the weaker real approximation bound $\mu(C_a)\le250/61$. The [main paper](manuscript.pdf) gives the exact value two by a separate argument, for every integer $a\ge2$.

## 1. Equal blocks

Write $d(n)$ for the last nonzero decimal digit of a positive integer. We use the modification of the factorial word in [Kakutani, Section 5](https://digicoll.lib.berkeley.edu/record/113092/files/math_s5_v2_p2_article-26.pdf#page=6). Put $g=(6,2,4,8)$ and $e_n=g(t(n))$, where

$$
 t(0)=0,\qquad t(5n+r)=t(n)+n+\delta_r\pmod4,\qquad
 \delta=(0,0,1,0,2).
$$

Thus $e_0=e_1=6$ and $e_n=d(n!)$ for $n\ge2$. For $M=5^m$, put $s_j(k)=t(k)+jk$ modulo four. Then $t(Mk+r)=s_m(k)+t(r)$ for $0\le r<M$. The derivation is given in Section 3 of the main paper.

Suppose the length-$L$ factors starting at $u$ and $u+p$ agree, with $p=Mh$, $5\nmid h$. The two positions have the same residue modulo $M$. One matching letter in a pair of aligned blocks forces the entire blocks to agree, as $g$ is injective. Thus each block met by the first factor satisfies $s_m(k)=s_m(k+h)$.

The forward differences of $s_m$ in residue classes $0,1,2,3$ modulo five are $m,m+1,m+3,m+2$ modulo four. They are distinct. For two consecutive matching blocks the first index must therefore be $4$ or $4-h$ modulo five. This permits at most three consecutive matching blocks. When $h=2$ the two residue classes are nonadjacent, allowing at most two blocks. When $h=1$ a matching block itself requires a zero difference, possible only in one of the first four classes and possibly the fifth. Thus

$$
 L\le p\quad(h\ge2),\qquad L\le2M\quad(h=1).
$$

A finite factor of length at least $p$ has period $p$ precisely when its prefix of length $L$ equal to its length minus $p$ matches at shift $p$. The supremum of length divided by period is therefore at most three. For $M=625^j$, the three consecutive blocks starting at $9M$ coincide since $t(9)=t(10)=t(11)$. This gives cubes of unbounded length.

## 2. Repetition with an initial segment

The Diophantine exponent is the limsup of $(u+p+L)/(u+p)$ for the matches above with $u+p$ tending to infinity. This is the convention allowing a prefix before the repeated block and a fractional final copy. For $h\ge2$ or $u\ge M$ the ratio is at most two. For $h=1$ and $u<M$, a match longer than $M$ would require $s_m(0)=s_m(1)=s_m(2)$. The residues $0,m,1+2m$ cannot all agree. This proves the upper bound. When $M=625^j$ the first two blocks agree, giving equality in the limit.

Restoring $e_0=e_1=1$ preserves the distant cubes. A new factor of exponent greater than three would have to begin with a 1 and repeat it at least three times, although only two 1s occur. For the prefix ratio, in either direction we can discard the first two positions by changing $u$ to $\max(u,2)$, losing at most two matching letters. This does not change the limsup. In particular we do not claim long square prefixes of the unmodified word. For the underlying repetition method see [Dresden](https://dresden.academic.wlu.edu/files/2017/08/lnzd2.pdf#page=10).

## 3. A separate estimate from finite matrices

Write $c_{j,n}=\mathrm i^{t(n)+jn}$, $Z_j(z)=\sum_{n\ge0}c_{j,n}z^n$, and $B_m(z)=\sum_{0\le n<M} c_{0,n}z^n$. With $x=1/a$, $Y=a^M$ and $j=m\bmod4$, we have $Z_0(x)=B_m(x)Z_j(1/Y)$. The absolute sum of the terms of $B_m(x)$ after its constant term is less than one even for $a=2$. Thus $B_m(x)\ne0$. The real number $X_a=\operatorname{Re}((1+3\mathrm i)Z_0(x))$ differs from $C_a=\sum_{n\ge1}d(n!)a^{-n}$ by a rational.

For integers $h,d>0$ make a matrix with $d$ columns and $2(h+1)$ rows, taking the real and imaginary parts of the rows $(c_{j,r+k})_{0\le k<d}$ for $0\le r\le h$. Full row rank modulo 101 implies full row rank over the rationals. For each $\eta=0,1,\mathrm i$ choose $Q_\eta(z)=1+\sum_{k=1}^d b_k z^k$ with rational coefficients to prescribe the coefficients of $Q_\eta Z_j$ at degrees $d$ through $d+h$ to be $0,\ldots,0,\eta$. The coefficient matrix on the unknowns is the given matrix with columns reversed. Let $P_\eta$ be the truncation through degree $d-1$. With $R_\eta=P_\eta/Q_\eta$,

$$
 Z_j-R_\eta=\eta z^{d+h}+O(z^{d+h+1}).
$$

The differences $R_0-R_1$ and $R_0-R_{\mathrm i}$ divided by $z^{d+h}$ tend to $1,\mathrm i$. Thus they are linearly independent over the reals for small positive $z$. The kernel of taking a real part after multiplication by a nonzero complex scalar has real dimension one. Hence at least two of the rational numbers

$$
 x_\eta=\operatorname{Re}\big((1+3\mathrm i)B_m(x)R_\eta(1/Y)\big)
$$

are distinct for all large $m$. Their errors are at most $K_2Y^{-d-h}$ since $|B_m(x)|\le2$. Their denominators are at most $K_1Y^d$. Indeed for a fixed positive integer $K$ clearing the rational and Gaussian rational coefficients, $Y^d KQ_\eta(1/Y)$ is integral and $Y^d KP_\eta(1/Y)$ is a Gaussian integer divisible by $Y$. This absorbs the denominator of $B_m(x)$. Each approximant uses the same real denominator for its real and imaginary coordinates. Different approximants can use different denominators.

## 4. Rank and spacing

The four rightmost columns give the first column counts at which the matrices have full row rank modulo 101.

|h|d|j=0|j=1|j=2|j=3|
|---:|---:|---:|---:|---:|---:|
|25|57|52|57|52|57|
|35|72|72|72|72|72|
|50|102|102|102|102|102|
|61|124|124|124|124|124|
|62|189|126|189|126|189|
|65|192|132|192|132|192|
|74|201|150|201|150|201|
|94|221|196|221|196|221|
|125|277|277|252|277|252|

Choose common $K_1,K_2\ge1$ for the finite collection. Order the thresholds $a^{h5^m}$ by $m$ and then by increasing $h$ in the table. At a repeated endpoint retain the earlier row with $h=125$. Given a large $q$ choose the first threshold at least $2K_1K_2q$. Write $h'$ for the preceding row's $h$ at this same scale, using 25 as the predecessor to 35. Some $x_\eta$ differs from $p/q$, giving

$$
 |X_a-p/q|\ge (K_1qY^d)^{-1}-K_2Y^{-d-h}
             \ge (2K_1qY^d)^{-1}.
$$

The preceding threshold gives $Y^d<(2K_1K_2q)^{d/h'}$. The maximum of these adjacent ratios is $189/61$. This proves irrationality by allowing multiples of a hypothetical rational representation, and gives $\mu(C_a)\le1+189/61$. Adding a rational preserves the exponent by transforming fractions in both directions.

From the entry directory run the following command with Python 3.11 or later and assertions enabled.

~~~sh
python -B support/set-01/factorial_word_mu_verify.py
~~~

The [program](../support/set-01/factorial_word_mu_verify.py) compares the letters with direct factorials, eliminates columns in 36 matrices and checks the adjacent ratios using exact fractions. The [separate binary calculation](../rechecks/binary.py) concerns the exact exponent in the main paper.
