# Integer zeros for two characteristic roots of unequal multiplicities

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-120](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-120) · [PDF](Note.pdf) · [TeX](Note.tex) · [Entry](../README.md) · [Reproduction](../REPRODUCE.md)

**Abstract.** We fix a negative real quotient $x\ne-1$ of characteristic roots conjugate over $\mathbb{Q}$ to its inverse. For multiplicities $m+1,m$ we determine all pairs of even and odd integer zero counts, including the case of prescribed leading signs. For multiplicities $4,1$ we prove uniqueness of the real quotient at six fixed positions. For both patterns of order five, the maximum over real quotients of infinite multiplicative order with a rational power is five. We also exclude six integer zeros of normalized span at most 48 for either two-root pattern of order five over the complex numbers.

## 1. A fixed quotient and consecutive multiplicities

Divide the sequence by the $n$th power of the root of larger multiplicity. Write $x$ for the other root divided by that root. We work with

$$
f_n=P(n)+x^n R(n),\qquad n\in\mathbb{Z},\quad \deg P=p>\deg R=q\ge0 .
$$

The roots are nonzero and $x$ is not a root of unity. The multiplicities are $p+1,q+1$. Indeed the shift minus a root lowers the polynomial degree at that root by one and preserves the degree at the other. Write $e,o$ for the counts of even and odd integer zeros. All zero counts refer to distinct positions.

**Theorem 1.** Fix $m\ge1$ and a real algebraic $x<0$, $x\ne-1$, conjugate over $\mathbb{Q}$ to $x^{-1}$. Set $p=m$, $q=m-1$. Prescribe the signs $A,B\in\{-1,1\}$ of the leading coefficients of $P,R$, respectively. Put

$$
\delta=(-1)^m AB\,\operatorname{sgn}(|x|-1).
$$

With real coefficients the attainable pairs are precisely the nonnegative integers satisfying

$$
\boxed{\quad e+o\le 2m,\qquad
e\le 2m-1+\mathbf{1}_{\{\delta=1\}},\quad
o\le 2m-1+\mathbf{1}_{\{\delta=-1\}}.\quad}
$$

Every such pair can be realized with real algebraic coefficients and all integer zeros nonnegative.

**The product obstruction.**
For any $p>q$, if the same positions admit the quotients $x$ and $x^{-1}$ with polynomials $P,R$ and $P_*,R_*$ of the indicated degrees, each position is a root of

$$
P(t)P_*(t)-R(t)R_*(t).
$$

This polynomial has degree $2p$. When $x$ is conjugate to $x^{-1}$, any $2p+1$ zero equations, after making $P$ monic, would give a consistent linear system over $\mathbb{Q}(x)$. Row reduction gives a solution in that field. Applying the embedding yields the reciprocal solution. Both first polynomials are monic of degree $p$ and the others have degree at most $q$, a contradiction. The argument does not assume algebraicity of the given coefficients.

**A single parity.**
First suppose $|x|>1$. At parity $a$ use $P(t)+(-1)^a|x|^tR(t)$. Its $(m+1)$st derivative is the positive exponential times a polynomial of degree $m-1$. Rolle's theorem with multiplicities bounds the real zero count by $2m$. If there are $2m$ distinct zeros, all are simple, so the signs at both ends agree. Hence $(-1)^m A=(-1)^a B$. Reversal $n\mapsto-n$ replaces $x$ by $x^{-1}$ and changes $AB$ to $-AB$, preserving $\delta$ and both counts. This proves necessity.

## 2. Realization with fixed leading signs

Assume $|x|>1$ by reversal. We first realize $2m$ positions. Choose any parities $a_1,\ldots,a_{2m}$ such that

$$
(-1)^{a_{m+1}}=\delta.
$$

This is possible for every allowed pair of total $2m$, by putting an occurrence of the required parity in slot $m+1$. Choose positive integers $b_1<\cdots<b_{2m}$ and let $n_i=L b_i+a_i$, with $L$ a sufficiently large even integer. Consider the matrix evaluated at these nodes, with columns in the order

$$
1,t,\ldots,t^m,\qquad x^t,tx^t,\ldots,t^{m-1}x^t .
$$

Only integer values of $t$ occur here. Write $D_P,D_R$ for the determinants obtained by deleting the last polynomial column and the last exponential column, respectively.

**Signs of the two determinants.**
In each determinant let $h$ denote the number of remaining exponential columns. It is $m$ in $D_P$ and $m-1$ in $D_R$. Expanding in these columns, a choice of $h$ rows $J$ contributes, up to the row permutation sign,

$$
x^{\sum_{i\in J} n_i} V(J)V(J^c),\qquad
V(J)=\prod_{\substack{i<j\\i,j\in J}}(n_j-n_i).
$$

The empty product equals one. The last $h$ rows give the unique largest exponent and have positive permutation sign. For any other choice the loss in exponent is at least $L-1$. The product of the two Vandermonde determinants grows as a positive constant times $L^{\binom{h}{2}+\binom{2m-h}{2}}$ for each choice. Thus the last-row term determines the sign for large $L$, also when $h=0$.

Both minors are nonzero. The signed maximal minors give a kernel vector of the required degrees. Numbering columns from zero, the two leading coefficients are $(-1)^mD_P$ and $D_R$. Their product has sign

$$
(-1)^m(-1)^{n_{m+1}}=AB .
$$

A common sign change gives the two prescribed signs. The coefficients lie in $\mathbb{Q}(x)$. By the product obstruction the chosen positions form the full integer zero set.

**Smaller totals.**
For $e+o<2m$, choose $e+o$ marked slots other than $m+1$ and assign their parities. Complete the parity list with the required pivot parity. Use $b_i=3i$ at all slots for the first construction. For the second use the same values at marked slots and $3i+1$ elsewhere. Use the same sufficiently large even $L$ in both. The two full zero sets intersect exactly at the marked positions.

Let the two sequences be $u,v$ with their leading signs already fixed. Choose a positive real algebraic $\alpha\notin\mathbb{Q}(x)$, for example the positive $k$th root of 2 for $k>[\mathbb{Q}(x):\mathbb{Q}]$, by Eisenstein's criterion. The leading signs of $u+\alpha v$ are preserved. Since $u_n,v_n\in\mathbb{Q}(x)$, cancellation is possible only where both vanish. This proves sufficiency. After any reversal, translation by a suitable even integer moves all the zeros into the nonnegative integers without changing either sign or parity. ∎

## 3. Two roots of total multiplicity five

For order five, write $Q=-R$ and put $d=q+1$. The zero equations are

$$
P(n)=x^n Q(n),\qquad
\deg P=4-d,\quad \deg Q=d-1,\quad d\in\{1,2\}.       \tag{1}
$$

The quotient $x$ is still nonzero and not a root of unity. We no longer assume it is conjugate to its inverse.

**Theorem 2.** For six prescribed distinct integers, at most one real $x$ satisfies (1) with $d=1$ for some $P,Q$. If it exists, it is negative and algebraic, has odd degree over $\mathbb{Q}$, and has no other real conjugate.

For real $x$ conjugate over $\mathbb{Q}$ to $x^{-1}$, the maximum number of zeros over all such ratios and coefficients is five for $d=1$ and four for $d=2$. For either pattern and any real $x\notin\{0,1,-1\}$, six distinct zero positions cannot be invariant under a reflection.

For $S=\{n_0<\cdots<n_5\}\subset\mathbb{Z}$ write

$$
g=\gcd(n_1-n_0,\ldots,n_5-n_0),\qquad
L(S)=(n_5-n_0)/g.
$$

**Theorem 3.** Let $x\in\mathbb{C}\setminus\{0\}$ have infinite multiplicative order. Let $P,Q$ have the degrees in (1). Every six-element set $S$ of integer solutions of (1) has $L(S)>48$.

Theorem 2 has no restriction on span. Theorem 3 uses finite computation. Both allow complex polynomial coefficients. The existence of six general nonsymmetric zeros at larger spans is left open.

**Why six positions?** The five polynomial coefficients contribute four free parameters after common scaling. Varying the quotient contributes one more. Thus six is the first count beyond this parameter total. A count of parameters by itself does not exclude special configurations.

### Relation to earlier arguments

Hagedorn's abstract [2](#references) assumes simple real characteristic roots. Both patterns above have a repeated root. The evaluation matrix with polynomial columns used in Section 6 is the repeated-root formulation of Fröberg and Shapiro [1](#references).

Theorem A of the main paper in [PC-MPRS-01-120](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-120) allows the moduli to vary. Theorem 1 here fixes the quotient and imposes a conjugacy hypothesis. The bound $2m$ can fail without conjugacy. For $m=1$ and $x=-2$, the sequence $1-3n-(-2)^n$ vanishes at $0,1,3$. The reflection construction in [PC-MPRS-01-126](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-126), Section 11, matches multiplicities on opposite sides. The two multiplicities here differ.

Theorem 1 classifies counts while allowing the positions to vary. For example, the upper bound $2m$ is attained with all $2m$ zeros at even positions when $\delta=1$. The construction selects the gaps between the even positions.

## 4. Uniqueness for a cubic and a geometric progression

For $d=1$, divide by $Q$ and retain the name $P$ for the quotient. At each prescribed integer the value of the cubic is real if $x$ is real. Four such values determine its coefficients over $\mathbb{R}$. Positive $x\ne1$ is impossible even at five positions. Indeed, $x^t-P(t)$ then has strictly positive fourth derivative.

Translate the six positions so $n_0=0$. As above, absorb the constant multiplier into the cubic. Put

$$
 w_i=\prod_{j\ne i}(n_i-n_j)^{-1},\qquad
 H(z)=\sum_{i=0}^5 w_i(-1)^{n_i}z^{n_i}.
$$

The functional $\sum_i w_i f(n_i)$ extracts the degree-five coefficient of the interpolant and kills every polynomial of degree at most four. Applied to $P(t)$ and $tP(t)$ it gives

$$
H(-x)=0,\qquad (-x)H'(-x)=0.
$$

The constant term is nonzero. In particular $x$ is algebraic. If $T$ counts the parity changes between adjacent positions, the six nonzero coefficients of $H$ have $5-T$ sign changes, since the $w_i$ alternate.

If two distinct negative ratios work, Descartes' rule of signs, counting multiplicities, gives $5-T\ge4$. The case $T=0$ is impossible by the same fourth-derivative argument, since all signs then agree. Thus the positions split into two consecutive blocks of opposite parity.

**A block of size at least four.**
Choose four of its positions $b_1<\cdots<b_4$ and a position $a$ of the other parity. The point $a$ is exterior to the four. Write $v_c=1/\prod_{u\ne c}(c-u)$ on these five nodes. With $s=\log |x|$, the fourth divided difference of $P$, after removal of the common sign at the $b_i$ and the factor $e^{sa}$, gives

$$
G(s)=\sum_{i=1}^4 v_{b_i}e^{s(b_i-a)}-v_a=0.
$$

Here $v_a>0$ and $G(0)=-2v_a$. Differentiating cancels $b_i-a$. Thus $G'(s)$ is the third divided difference at the $b_i$ of $t\mapsto e^{s(t-a)}$ and has the sign of $s$ for $s\ne0$. If $a<b_1$, then $G(-\infty)=-v_a<0$, so only the increasing branch can have a zero. If $a>b_4$, then $G(+\infty)=-v_a<0$, so only the decreasing branch can have a zero. This excludes two ratios.

**Two blocks of size three.**
Write the blocks as $A<B$. After a possible sign change, $H(e^s)$ is the sum over $A$ minus the sum over $B$ with weights $w_i$ and values $e^{s n_i}$. The first sum is minus the second divided difference on $A$ of

$$
\frac{e^{st}}{\prod_{b\in B}(b-t)}.
$$

The second sum is the second divided difference on $B$ of $e^{st}/\prod_{a\in A}(t-a)$. Both functions are positive and strictly log-convex on their respective intervals, hence strictly convex. The signed combination is strictly negative. This excludes even one ratio.

Finally, interpolating the cubic at any four positions gives coefficients in $\mathbb{Q}(x)$. Each real conjugate supplies another admissible ratio by applying the field embedding to the six equalities. Uniqueness leaves one real conjugate. The others occur in nonreal pairs, proving odd degree.

## 5. Conjugacy, reflection and sharpness

For $d=1$ a real quotient conjugate to its inverse cannot supply six zeros. Indeed, Section 4 would give uniqueness of the quotient at these positions, but conjugation supplies $x^{-1}\ne x$. For $d=2$ the product obstruction in Section 1 gives at most four zeros.

If a set of positions is invariant under $n\mapsto c-n$ with integer $c$, then

$$
P(c-n)=(x^{-1})^n x^c Q(c-n)
$$

at those positions. Thus six such positions contradict Section 4 for $d=1$, and even five reflected positions are impossible for $d=2$ by Section 1. Any reflection of a nonempty finite set of integers onto itself has integer $c$.

**Examples attaining the bounds.**
Take $x=-2-\sqrt3$. Its other conjugate is $x^{-1}=-2+\sqrt3$. For $d=1$ take

$$
P(t)=1-3t^2-\frac{\sqrt3}{2}(t^3+t),\qquad Q(t)=1 .
$$

At $0$ the value is $1$. At $\pm1$ the values are $-2\mp\sqrt3$, and at $\pm3$ they are $-26\mp15\sqrt3$. These equal the respective powers of $x$. By uniqueness there is no sixth zero.

For $d=2$ set $u=-3x/(x-1)$ and $Q(t)=t+u$. Interpolate $P$ at $0,1,2$ from the values of $a_n=x^n(n+u)$. The third forward difference is

$$
\Delta^3 a_0=(x-1)^3u+3x(x-1)^2=0.
$$

Consequently the value at $3$ also agrees. The second difference is $-x(x-1)\ne0$, so the polynomial is quadratic. The product obstruction excludes any further zero. Both examples have minimal order five, since each successive application of the shift minus one root lowers the degree of its own polynomial by one and preserves the degree at the other root.

### Restrictions on the pattern of gaps

For every fixed positive integer $h$, there are at most three pairs of zero positions at difference $h$. In fact the initial position of each pair is a root of

$$
P(t+h)Q(t)-x^h P(t)Q(t+h).
$$

This is a cubic with leading coefficient $(1-x^h)\operatorname{lc}(P)\operatorname{lc}(Q)\ne0$. No division by $Q(t)$ is needed. The observation applies over $\mathbb{C}$ as well.

Thus six zeros, if they exist, require more than a large unscaled span. A common dilation may be removed by substituting $n=n_0+gm$ in (1). The new ratio $x^g$ is still nonzero and not a root of unity. Both degrees are preserved. This proves the reduction to $L(S)$ used below.

## 6. An exact check of the normalized span

For a translated six-element set $S\subset\{0,\ldots,48\}$ containing zero, form the matrix with rows indexed by $n\in S$ and columns

$$
n^j\quad (0\le j<5-d),\qquad n^j X^n\quad(0\le j<d).
$$

A solution at $X=x^g$ forces rank below five. We use the repeated-root matrix formulation of Fröberg and Shapiro [1](#references). The following finite check uses all $\binom{48}{5}=1{,}712{,}304$ sets containing zero, including those with a further common divisor.

**Expansion in minors.**
For five increasing nodes $t_i$, $0\le i<5$, let $V(J)=\prod_{i<j,\ i,j\in J}(t_j-t_i)$. Expansion along the last $d$ columns gives, up to an overall sign,

$$
\sum_{|J|=d}(-1)^{\sum_{i\in J}i}
V(J)V(J^c)X^{\sum_{i\in J}t_i}.
$$

The lowest term is unique, so the polynomial is nonzero. Remove powers of $X$, $(X-1)^{d(5-d)}$ by checked exact division, and all powers of $X+1$. The removed roots are excluded. Take the polynomial gcd of the minors omitting the last and penultimate nodes, then intersect with the other four by successive gcds. Every nonconstant residual has only cyclotomic factors.

**Interpolation check.**
Take the first $5-d$ nodes as $A$. For each other node $b$ form the interpolation error

$$
R_b(X)=X^b-\sum_{i\in A} X^i
\prod_{j\in A\setminus\{i\}}\frac{b-j}{i-j}.
$$

This eliminates the polynomial columns. Up to row scaling the remaining column for $d=1$ is $R_b$. For $d=2$ the rows are $(R_b,XR'_b)$, since the weights do not depend on $X$. Compute the gcd of the entries or of the three two-row determinants respectively, ignoring factors at $0,1,-1$. For each nonconstant primitive gcd, successive removal of all factors shared with $X^h-1$, $2\le h\le48$, leaves a constant. This independently checks the exclusion without irreducible factorization.

| Pattern | Nonconstant after two minors | After all minors | Distinct primitive gcds |
| --- | ---: | ---: | ---: |
| 4 + 1 | 5,323 | 5,323 | 11 |
| 3 + 2 | 132,030 | 98,504 | 27 |

Both methods give the last two columns. No allowed ratio survives, proving Theorem 3.

**Reproduction.** Run `verify120.py` with Python 3.12, assertions enabled and `python-flint` 0.8.0. The two reductions share FLINT. The other tests check the two examples and 680 cofactor signs for $m\le4$. They illustrate the proof for general $m$.

## 7. A cubic and a rational geometric progression

**Theorem 4.** For a rational quotient $x\notin\{0,1,-1\}$, the maximum number of integer solutions of (1), over all such quotients and all allowed coefficients, is five for each of $d=1,2$.

At $x=-4$, take $Q=1$ and $P(t)=\sum_{i=0}^3(-5)^i\binom{t}{i}$ for the positions $0,1,2,3,5$. For $d=2$ take $P(t)=-300t^2+440t-32$ and $Q(t)=5t-32$ for $0,1,2,4,6$. Direct substitution verifies both lists.

Suppose six positions exist. Apply the normalization in Section 5 and reverse the positions if necessary, replacing $x$ by its reciprocal. The resulting span is $N\ge49$ by Theorem 3. A positive ratio is impossible. For $d=1$ use Section 4. For $d=2$ take real parts after scaling $Q$ to be monic. Three differentiations leave an exponential times a nonconstant linear polynomial, contradicting Rolle's theorem. Write $x=-w/v$ in lowest terms with $w>v\ge1$.

**Bounds at both ends for $d=1$.**
Scale $Q$ to one and write the positions as $0,a,b,c,f,N$ in increasing order. Set $H=N-c$ and $G=c-b$. For $p^e\parallel w$, interpolate $P(0)=1$ from $b,c,f,N$. Every numerator contains $p^{eb}$ after clearing powers of $v$. Some product of the three node differences at one node must be divisible by $p^{eb}$, since otherwise each term has positive $p$-adic valuation. Thus $p^{eb}\le N^3$. Reversing gives $H\le3\log_2N$ if $v>1$.

If $v=1$, interpolate $P(N)$ from $0,a,b,c$. Number the nodes from right to left by $j=0,1,2,3$. For a node at distance $t\ge H+j$ from $N$, the absolute contribution divided by $w^N$ is at most

$$
 2^{-t}\binom{t+3-j}{3-j}\binom{t-1}j .
$$

Indeed the factors for the nodes to its left and right are bounded by $1+t/i$ and $t/i-1$, respectively, for the $i$th neighbor on each side. For $t\ge10$ the bound decreases, since the ratio is $(t+4-j)t/(2(t+1)(t-j))<1$. For $H\ge10$ the sum at $t=10+j$ is $3529/4096<1$, impossible. Hence $H\le9$.

**The middle gap.**
Write $P=B+C A$, where $A(t)=t(t-a)(t-b)$ and $B$ interpolates at $0,a,b$ with degree at most two. For some $z\in\{f,N\}$ we have $B(z)A(c)-B(c)A(z)\ne0$. Otherwise $\log A$ at $c,f,N$ would agree with an affine function of slope $\log|x|$, contrary to strict concavity. Multiply the difference by $ab(b-a)v^b$. The result is an integer by interpolation and is divisible by $w^c$ by replacing $B$ with $P$ and clearing the remaining powers of $v$. In the interpolation sum each term has a factor $z-c$, four node differences of size at most $N$ and one of $b-a,b,a$ in absolute value. Indeed the basis polynomial at $i$ is $A(t)/((t-i)A'(i))$. Thus $w^G\le 2bHN^4$.

Put $L_i=\log_i N$. If $w\ge3$, some $p^e\parallel w$ is at least three. Thus $b\le3L_3$, $H\le3L_2$ and

$$
 N=b+G+H\le 7L_3+3L_2+\log_3(18L_3L_2).
$$

At $49$ the right side is below $49$ since $L_3<18/5$, $L_2<17/3$ and $18L_3L_2<3^6$. Its derivative is less than one for $N\ge49$.

For $w=2$ we have $v=1$, $H\le9$. Of the three differences at any one of $b,c,f,N$, at most two are multiples of eight and at most one a multiple of sixteen, since $c,f,N$ lie in an interval of length nine. The valuation bound gives $b\le L_2+3+2$. Hence

$$
 N\le 5L_2+14+\log_2(18(L_2+5)).
$$

At $50$ this is strictly below $50$ since $L_2<17/3$ and $192^3<2^{23}$. The derivative stays below one thereafter. At $49$ we have $b\le10$ and $2^G\le180\cdot49^4<2^{30}$, giving $N\le10+29+9=48$. This settles the cubic case.

## 8. A quadratic and a linear polynomial

Assume $d=2$ with the normalization of Section 7. The polynomials cannot have a common root. Otherwise division leaves an affine polynomial agreeing with $x^n$ up to a nonzero constant at five nodes. In fact even four are impossible. After scaling, the affine function is real by interpolation. One of $|x|^t,-|x|^t$ has monotonicity opposite to its slope and meets it at most once. The other meets it at most twice by strict convexity or concavity.

The four rows at any four positions in the matrix of Section 6 are independent. Otherwise both $x^n$ and $nx^n$ agree there with polynomials of degree at most two. Multiplying the first interpolant by $t$ and subtracting the second gives a cubic vanishing at four positions. It is identically zero, making the first interpolant affine, a contradiction.

Write the positions as $0,A,A+h,A+z,A+D,N$ with consecutive positive gaps $A,h,k,\ell,E$. Thus $z=h+k$, $D=z+\ell$, $J=k+\ell$ and $N=A+D+E$. In the determinant expansion in Section 6, omit $A+h$. The smallest exponent comes from $0,A$ and the next is greater by $z$. Omit $A+z$ instead. The largest exponent comes from $A+D,N$ and the next is smaller by $J$. Clearing denominators and using coprimality yields

$$
       w^z\mid AE\ell(E+\ell),\qquad v^J\mid EAh(A+h).
$$

For $v=1$, compare the leading term with the other nine, each with coefficient of magnitude at most $N^4$, to get $w^J\le9N^4$. Thus $z\le4\log_2N$ and $J\le4\log_2N+\log_2 9$ in all cases.

**The outer gaps.**
Translate the middle four positions to $T=\{0,h,z,D\}$ and absorb the common power of $x$ into $Q$. The two outer positions are now $-A,D+E$. Take the signed maximal minors of the four rows as the vector of coefficients of $(P,-Q)$. This is legitimate by the rank assertion. For $t$ equal to either outer position, expansion with a fifth row $(1,t,t^2,0,0)$ or $(0,0,0,1,t)$ shows that, up to signs, the terms are

$$
 \begin{array}{ll}
 P(t)&(i-j)(b-c)(t-b)(t-c)x^{i+j},\qquad
       \{i,j\}\subset T,\ \{b,c\}=T\setminus\{i,j\},\\
 Q(t)&(t-i)V(T\setminus\{i\})x^i,\qquad i\in T .
 \end{array}
$$

Here $V$ is the product of positive pairwise differences. Put $U=v^{D+z}P$ and $W=v^D Q$. Both take nonzero integer values at the outer nodes. We have

$$
 (-w)^A U(-A)=v^{A+z}W(-A),\qquad
 v^{D+E-z}U(D+E)=(-w)^{D+E}W(D+E).
$$

Thus $w^A\le |W(-A)|\le4ND^3w^D$ and $w^{D+E}\le|U(D+E)|\le6N^2 D^2w^{D+z}$. Adding the resulting logarithmic bounds and using $D\le z+J$ gives

$$
 N\le2D+z+\log_2(24N^3D^5)\le28\log_2N+\log_2 1944.
$$

At $256$ the right side is below $235$, with derivative less than one thereafter. Consequently $49\le N\le255$.

**Exact exclusion.**
Now $z\le31$, $J\le35$, $\ell\le34$ and $D\le65$. The outer bounds give $A\le D+34\le99$ and $E\le z+35\le66$ (use $D<N<256$). The function `rational_tests` in `verify120.py` implements the following enumeration.
1. Take $1\le\ell\le34$, $1\le E\le66$ and set $y=E\ell(E+\ell)$. Take $2\le w\le\sqrt{99y}$ and positive multiples $A\le99$ of $w^2/\gcd(w^2,y)$. This follows from $w^z\mid Ay$ and $z\ge2$.
2. Take $2\le z\le31$ with $w^z\mid Ay$. Enforce $49\le N\le255$, $A\le D+34$ and $E\le z+35$. For $1\le h<z$ with $J=D-h\le35$, take $1\le v<w$ coprime to $w$ with $v^J\mid EAh(A+h)$.
3. For each tuple, interpolate the columns $x^t,tx^t$ at $0,A,A+h$ by quadratics. Form their two residual rows at $A+z,A+D$. Clear denominators in both rows by the same factor $A(A+h)h\,v^{A+D}$.
All $983{,}157$ resulting two-by-two determinants are nonzero. Hence the first five rows already have rank five. This proves Theorem 4. □

## 9. Real quotients with a rational power

**Theorem 5.** Suppose $x$ is real, $x\notin\{0,1,-1\}$ and $x^m\in\mathbb{Q}$ for some positive integer $m$. For both multiplicity patterns in (1) the sharp upper bound, over this class, is five.

Assume six zeros and again normalize the positions to have minimum zero, gcd one and maximum $N\ge49$. Take $|x|>1$ by reversal. These changes preserve the rational power hypothesis. Let $D$ be least with $q=x^D\in\mathbb{Q}$. By Theorem 4, $D>1$. All conjugates of $x$ have modulus $|x|$, so the absolute norm gives $|x|^{[\mathbb{Q}(x):\mathbb{Q}]}\in\mathbb{Q}$. Hence $D=[\mathbb{Q}(x):\mathbb{Q}]$ and the minimal polynomial is $X^D-q$. We may take $P,Q$ over $K=\mathbb{Q}(x)$ by interpolation for $d=1$ and by the four-row rank assertion for $d=2$. A positive conjugate is impossible by Section 7. Thus $x<0$ and $D$ is odd.

**The cubic case.**
Take $Q=1$. For the six nodes put $w_n=1/\prod_{t\ne n}(n-t)$. Both sums $\sum w_n x^n$ and $\sum n w_n x^n$ vanish. Independence of the powers $1,x,\ldots,x^{D-1}$ splits these identities by residue modulo $D$. No class can have just one or two terms. Thus there are two triples $a+Dh_i$ and $b+Dk_j$ since the gcd is one. In particular $r=a-b$ is coprime to $D$. Project $P$ onto the coordinate of $x^a$ in this basis, using $0\le a,b<D$. The resulting polynomial vanishes on the second triple. Consequently $q^{h_i}$ is a fixed nonzero multiple of

$$
 F(h_i)=\prod_j(r+D(h_i-k_j)).
$$

The analogous expression for $q^{k_j}$ exchanges the triples and negates $r$. For positive differences $h,k$ within the respective lists of indices $h_i,k_j$, subtraction and division give

$$
 \frac{q^h-1}{h}\equiv\frac{3D}{r},\qquad
 \frac{q^k-1}{k}\equiv-\frac{3D}{r}\pmod{D^2}.
$$

Indeed each factor ratio for the first expression has the form $1+Dh/(r+D(h_i-k_j))$. All congruences are in rationals with denominators prime to $D$ after cancellation. Both left sides are congruent to $(q^{hk}-1)/(hk)$. To see this, for $y\equiv1\bmod D$ the mean of $1,y,\ldots,y^{k-1}$ is one modulo $D$. In the binomial expansion each further term is $\binom{k-1}{j-1}(y-1)^{j-1}/j$ with $j\ge2$, and $v_p(j)\le j-2$ for every odd prime $p$. The two original quotients are multiples of $D$, proving the claim.

Hence $D\mid6$ and $D=3$. In particular $v_3(q^h-1)\ge2+v_3(h)$. Since $q$ is a unit at three, $v_3(q^{2h}-1)=v_3(q^2-1)+v_3(h)$ by lifting the exponent. Thus $q^2\equiv1\bmod9$. Writing $q=u/v$ in lowest terms, $|u|>v>0$, we have $9\mid u-v$ or $9\mid u+v$, giving $|u|\ge5$.

For either triple of span $W$, division of the endpoint identities gives $|u|^{W/3}\le N^3$ by coprimality, since the ratio on the right is a quotient of two products of three node differences. The two intervals spanned by the triples intersect. Otherwise the absolute product of differences from the right triple would decrease strictly while the geometric sequence increases in modulus. Thus $N\le18\log_5N$, impossible for $N\ge49$ since $49^2<5^5$ and the right side has derivative below one.

## 10. The two polynomials of positive degree

Take $d=2$ under the hypotheses of Section 9. Scale $Q(t)=t-\rho$. As in Section 8, $P,Q$ have no common root. No residue class modulo $D$ can contain four nodes. Indeed for $\zeta$ a primitive $D$th root of unity use the embedding $\sigma(x)=\zeta x$. If four nodes are congruent to $i$, then $P^\sigma Q-\zeta^i P Q^\sigma$ vanishes at those nodes and hence identically, having degree at most three. Evaluating at all six nodes forces them all into class $i$, contradicting the gcd condition.

**Counting the classes.**
Delete any node. Among the ten unordered pairs of the remaining five, no residue of a pair sum occurs exactly once. Otherwise its single nonzero term in the determinant expansion in Section 6 could not vanish after projection onto the corresponding basis coordinate of $K$.

- The patterns $3+3$ and $3+2+1$ allow a deletion leaving $3+2$, with a unique sum from the pair in the smaller class. For $3+1+1+1$, deleting any singleton forces the sum of the two remaining singleton residues to equal twice the triple residue. This cannot hold for all three choices.
- For $2+2+1+1$, name the doubled classes $a,b$. After deleting either singleton, $2a$ must equal $b$ plus the surviving singleton, impossible for both choices since $2a\ne2b$.
- For $2+1+1+1+1$, name the doubled class $a$ and the others $b,c,d,e$. Delete a copy of $a$. The sum $b+c$ must equal $d+e$ or, after interchanging $d,e$, equal $a+d$. In the latter case deletion of $d$ from the original six would isolate $b+c$, since $a+d$ differs from both $2a$ and $a+e$. Thus all three pairings of the four singletons must have equal sums on the two sides. Subtraction contradicts the oddness of $D$.
- With six distinct classes, pairs of the same sum are disjoint. Every occurring sum needs three pairs, since otherwise a deletion can isolate one. Thus each corresponding reflection preserves the set. Composing two reflections from sums sharing a summand gives translation by a difference. The differences generate the full group. Hence $D=6$, impossible.

Only $2+2+2$ remains. For residues $a,b,c$, deleting one $c$ forces $2a=b+c$ and $2b=a+c$. Cycling the roles gives $D\mid3(a-b)$ for all differences. Hence $D=3$.

**A contradiction modulo three.**
Write the class $i$ as $\{a_i,b_i\}$ with $b_i-a_i=3g_i>0$ and put $A_i(t)=(t-a_i)(t-b_i)$, using indices modulo three. The number $q=x^3$ is a unit at three. Indeed, delete one node. In the determinant, project onto the residue given by the sum of the two remaining doubled classes. Only the four pairs joining these two classes contribute. Each coefficient is a unit at three since the complementary triple meets all three classes. Both extreme exponents are attained once. If $v_3(q)\ne0$, one term has strictly smallest valuation after projection, impossible.

We have $\rho\notin\mathbb{Q}$. Otherwise $\sum w_n x^n Q(n)=\sum n w_n x^n Q(n)=0$ splits into two equations on each pair, impossible as both coefficients $w_n Q(n)$ are nonzero. Choose a rational linear form $\lambda$ on $K$ with kernel spanned by $1,\rho$. Apply it coefficientwise and put

$$
 F_i(t)=\lambda(x^{-i}P(t)),\qquad L_j(t)=\lambda(x^{-j}Q(t)),\quad j=1,2.
$$

Then $F_i=c_i A_i$, since $F_i$ vanishes at both nodes of class $i$. Here indices of $F$ are integers and $F_{i+3}=q^{-1}F_i$. Neither $L_j$ vanishes identically. Otherwise the kernel would be invariant under multiplication by $x^{-j}$ and would contain all powers of this degree-three element.

For both nodes $n$ of class $i$ we have $F_{i+j}(n)=q^{(n-i)/3}L_j(n)$. Thus each $c_{i+j}$ is nonzero, since otherwise $L_j$ would vanish at two points. It follows that $L_j(n)\ne0$ for both nodes. Division gives

$$
 \frac{A_{i+j}(b_i)}{A_{i+j}(a_i)}
       = q^{g_i}\frac{L_j(b_i)}{L_j(a_i)} .
$$

The left side is one modulo three. If $q^{g_i}\equiv-1\bmod3$, then

$$
 \frac{L_1'}{L_1(a_i)}
   =\frac{L_1(b_i)/L_1(a_i)-1}{3g_i}
$$

has negative valuation. This forces $L_1$ to be nonconstant with root congruent to $a_i$ modulo three. Thus at least two classes satisfy $q^{g_i}\equiv1\bmod3$.

Choose $\epsilon\in\{1,-1\}$ with $\epsilon q=1+3\mu\equiv1\bmod3$. In either of these two classes $\epsilon^{g_i}=1$, so $(q^{g_i}-1)/(3g_i)\equiv\mu\bmod3$ by the binomial calculation in Section 9. For the ratio of the two quadratic values, the corresponding difference quotient is congruent to $-2/j$, by expanding the two linear factors. Subtracting one, dividing by $3g_i$ and reducing modulo three gives

$$
               \frac{L_j'}{L_j(a_i)}\equiv-2/j-\mu\pmod3.
$$

A nonzero right side would imply equal residues for the reciprocals on the left in two distinct classes. Their difference is the difference of the two $a_i$, a unit. Hence the right side must vanish for both $j=1,2$, which is impossible. This proves Theorem 5. □

## References

1. R. Fröberg and B. Shapiro, [On Vandermonde varieties](https://staff.math.su.se/shapiro/Articles/Vandermonde.pdf#page=7), *Math. Scand.* **119** (2016), 73–91. See p. 79.
2. T. R. Hagedorn, [Zeros of a real linear recurrence of degree n ≥ 4](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/), *C. R. Math. Rep. Acad. Sci. Canada* **27** (2005), 41–47. Abstract.
