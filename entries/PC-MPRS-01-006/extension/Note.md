# A four-point inequality for sums and differences

Yang-Guang Yang · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544)

Mathematical Problems and Related Studies, Volume I · [PC-MPRS-01-006](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-006) · v1.0.0

[Local article](../papers/manuscript.pdf) · [Exact calculation](verify006.py) · [Expected output](expected.txt)

**Abstract.** If $C,E$ are finite sets of real numbers with $|C|\ge6$ and $|E|=4$, then $2|C-E|\ge |C+E|+|E+E|$. The proof combines a collision count with a finite calculation on four integers of span at most 27. As a consequence, a minimal product-dominant set of at least ten positive integers cannot have exactly four elements outside an extremal prime valuation layer. An enumeration by largest prime factor then gives lower bounds of 101 for the diameter and 102 for the maximum, without a rank hypothesis.

## 1. The inequality

For finite sets write $C\pm E=\{c\pm e:c\in C,e\in E\}$. We prove
$$
2|C-E|\ge |C+E|+|E+E|,\qquad |E|=4,\quad |C|\ge6. \tag{1}
$$
Neither set is required to consist of integers, and they need not be disjoint. Equality occurs for $E=\{0,1,2,5/2\}$ and $C=\{0,1\}-E$. Here $|C+E|=13$, $|C-E|=11$ and $|E+E|=9$. One cannot replace six by five in general. For $E=\{0,1,2,5\}$ and $C=\{0,3,4,5,6\}$ the three cardinalities $|C+E|,|C-E|,|E+E|$ are $12,10,9$, respectively.

Put $c=|C|$, $h=|E+E|$, $x=|C+E|$, $y=|C-E|$. If $E$ is centrally symmetric then $x=y\ge c+3$ and $h\le9$, proving (1). The size bound follows by listing the sums along any increasing lattice path in the sorted addition table. We henceforth exclude symmetric $E$.

## 2. A small list of possible violations

Let $x_i,y_i$ count values of multiplicity $i$ in the two tables, for $1\le i\le4$. In either table the multiplicities sum to $4c$. There is a common collision count
$$
 K=x_2+3x_3+6x_4=y_2+3y_3+6y_4.
$$
In fact, $K$ is the sum over positive distances of the product of their two representation counts in $C$ and $E$. Thus $K\le 2\binom{c}{2}$, improved to $\binom{c}{2}$ for $h=10$. Three occurrences of a distance in $E$ would force a four-term arithmetic progression. Two would force a repeated pair sum.

The sum of $i(5-i)$ over represented values, with $i$ their multiplicity, is also the same in both tables by the two moment identities. It lies between four and six times the number of values. Hence $x\le3y/2$. If $2y-x<h$ then $c+3\le y<2h\le20$, giving $6\le c\le16$. For each $j=1,2,3$, at least $2j$ values have multiplicity at most $j$. These include the first and last $j$ values in sorted order. A value with $r$ representations has at least $r-1$ smaller and $r-1$ larger values by varying one coordinate.

Write $t=x_4$ and let $T$ be the corresponding set of sums. Each $z\in T$ satisfies $z-E\subseteq C$. Therefore $y\ge t+h-1$ when $t>0$, since $T-E-E\subseteq C-E$. Likewise $x\ge y_4+h-1$ when $y_4>0$. For $t\ge2$ we have $c\ge t+4$. Indeed, any two distinct translates of $-E$ intersect in at most two points. The first two translates in order contribute at least six points and every further translate increases the maximum.

If $h=10$, any two translates of $-E$ with distinct shifts meet in at most one point. The union of any $r$ full translates gives $c\ge 4r-\binom r2$ for $2\le r\le t$. If $t>0$, fix one full translate. Each sum of multiplicity three uses at least two points outside it. Such pairs cannot be reused by a distinct sum of multiplicity three, so $x_3\le\binom{c-4}{2}$.

The finite moment test in [verify006.py](verify006.py) enumerates the nonnegative multiplicity counts using these necessary conditions. For $h\le8$ it tests the weaker violation $2y-x<8$ and omits both bounds involving $t+h-1$ and $y_4+h-1$. For $h=9,10$ it tests $2y-x<h$. Specifically it loops over $x_4,x_3,x_2$ subject to $4x_4+3x_3+2x_2\le4c$, obtains $x_1$ by subtraction, and pairs the records with all analogous records having the same $K$. The surviving possibilities are
$$
\begin{array}{c|c|c|c}
 h&c&t&x_3\\ \hline
 9&6&2&0,1,2,3\\
 9&7&3&0,1\\
 9&8&4&0,1\\
 10&6&1&1\\
 10&7&2&0,1,2
\end{array} \tag{2}
$$

## 3. Why three-term sums suffice

When $h=9$ and $t\ge3$ in (2), we have $c=t+4$. Each pair of consecutive full translates intersects in at least two points. Indeed, each earlier or later translate contributes a new extreme point when added outwards from that pair. The repeated positive distance must come from an arithmetic triple, since two disjoint equal gaps give central symmetry. There is only one such distance, because there is only one repeated unordered pair sum. By scaling and translating, write $E=\{0,1,2,w\}$, with the consecutive shifts spaced by one. An integer $w$ must be at most $-3$ or at least $5$, since $w=-2,-1,3,4$ give at most eight sums. Thus the first three full translates together contain eight points. After shifting, these are the five integers from $-2$ to $2$ and the disjoint set $\{-w,1-w,2-w\}$. Adding the remaining translates gives $c\ge t+5$, a contradiction.

In every remaining case translate $C$ to place one full sum at zero. For $h=9,c=6$ the two full translates must meet in exactly two points. For $h=10,c=7$ they must meet in exactly one. For $h=10,c=6$, the full translate and the three points arising from a triple sum must meet in exactly one. Each union fills $C$. Therefore
$$
 C=(-E)\cup(z-F),\qquad z\in(E-E)\setminus\{0\},
$$
where $F=E$ for two full translates and $F$ is a three-point subset for the last case. The condition on $z$ follows from the intersection. Every comparison within $C$, $C+E$, $C-E$ or $E+E$ is a comparison of two sums of at most three terms of $E$ on each side, after moving negative terms across. The two sides have the same number of terms and repetitions are allowed.

## 4. A bounded integer model

We show that the order and all equalities between triple sums of four ordered real points can be preserved on four integers in $[0,27]$. Translate the smallest point to zero and use the three consecutive gaps as coordinates. Take all homogeneous comparisons of triple sums, retaining equality or the weak inequality in the observed direction. Include nonnegative gaps. Intersect this closed cone with the plane where the sum of the gaps is one. Its nonempty compact section has dimension at most two.

A vertex lies on two independent homogeneous boundary planes. Each normal is a sum of at most three signed interval rows in the gap coordinates, by pairing the terms on either side. A signed interval row has consecutive entries equal to $1$ or to $-1$, with other entries zero. A gap constraint also has this form. The cross product of the two normals, oriented to have positive coordinate sum, gives an integer vector on the corresponding ray. Its coordinate sum is at most nine. Indeed, it is the absolute determinant with third row $(1,1,1)$. Multilinearity gives at most nine determinants with signed interval rows. Each has absolute value at most one. To see this, difference consecutive columns, keeping the first column. Each row then has at most one entry of either sign. Expand along a row with at most one nonzero entry or use the zero row sums when every row has two.

Choose affinely independent vertices spanning the section, at most three in total. Sum their oriented integer vectors. Every required strict inequality holds because it holds at the original normalized point, is weak throughout the section and cannot vanish at all spanning vertices. This also makes all gaps positive. The resulting integer span is at most $3\cdot9=27$. Comparisons of shorter sums follow by padding both sides equally.

The direct test enumerates $E=\{0,i,j,k\}$ for $1\le i<j<k\le27$, all distinct nonzero shifts from $E-E$, and each possible $F$ in Section 3. It retains the required union size and computes the two sets directly. Counting choices of parameters, with no quotient by symmetry, gives
$$
\begin{array}{c|r|r}
 (h,c)&\text{choices}&\min(2y-x-h)\\ \hline
 (9,6)&1544&0\\
 (10,6)&82512&0\\
 (10,7)&27504&1
\end{array}
$$
No violation survives. This proves (1).

## 5. Product-dominant sets

For a finite nonempty set of positive integers put $\delta(A)=|AA|-|A/A|$. Assume $\delta(A)>0$ and every proper nonempty subset has surplus at most zero. Suppose $|A|\ge10$ and the complement $V$ of an extremal prime valuation layer $U$ has size four. The quotients in $U/U$, $U/V$ and $V/U$ have distinct valuation signs. Hence
$$
0<\delta(A)-\delta(U)\le |UV|+|VV|-2|U/V|\le0,
$$
where the last inequality is (1) for $C=\log U$ and $E=\log V$. This contradiction excludes a four-point complement. It does not require the values in $V$ to be at the same level. Together with the one-, two- and three-point exclusions in the [companion article](../papers/manuscript.pdf), this forces each prime occurring in some member to divide at least five members. A prime common to every member already has that property.

## 6. Computation and sources

Use Python 3.10 or later to run `python -B verify006.py`. Compare every line with the [stored output](expected.txt). The enumeration in Sections 2 and 4 is part of the proof. The reduction to that finite enumeration is given above.

The minimum of the largest element and the minimum diameter are separate problems. The product and quotient problem appears in [Shetty and Shankar](https://jangjeonopen.or.kr/public/upload/1730504359-pjms27-4-%20%2818%29.pdf#page=9). The [university bulletin](https://staloysius.edu.in/storage/files/bulletin/SAU%20-%20IQAC%20Bulletin%20June%202025%20-%20July%202025.pdf#page=70) records Anupriya Shetty's thesis. Its full text remains unavailable for comparison. The argument in this note uses the two moment identities underlying the companion article. No claim of priority is made.

## 7. An interval theorem

**Theorem.** Suppose $A$ is a finite set of positive integers with $|AA|>|A/A|$. Write $D(A)=\max A-\min A$ and $N(A)=\max A$. Then
$$
                  D(A)\ge101,\qquad N(A)\ge102.
$$
The bounds apply at every rank. The set
$$
        \{2,3,4,6,8,9,27,32,72,96,108,144,216\}
$$
has 60 products and 59 quotients. Thus the respective minima are at most 214 and 216. Theorem 3 of the companion article determines them at rank at most two.

**Proof.** Assume a counterexample exists. Pass to an inclusion-minimal witness, which does not increase either parameter. Since $N(A)\ge D(A)+1$, it suffices to exclude actual diameters $1\le w\le100$. Write $n=|A|$, $a=\min A$, $b=a+w$. We recall why $n\ge10$ in this range.

Theorem 1 of the companion article excludes $n\le7$. At sizes eight and nine the results of [Hegarty (Theorem 1)](https://arxiv.org/pdf/math/0611582#page=3) and [Penman and Wells (Theorem 22)](https://math.colgate.edu/~integers/n57/n57.pdf#page=23), respectively, give finitely many affine classes of sum-dominant integer sets. Apply this to the increasing logarithms of the elements of $A$, normalized to start at zero and end at one. The product and quotient cardinalities become the sum and difference cardinalities. The complete pattern of equalities and strict inequalities between pair sums also determines the equalities between differences. Together with ordering and normalization it describes a relatively open set in a rational affine subspace. If the dimension were positive, infinitely many distinct rational points in that set would, on clearing denominators, give integer examples. Each affine class has at most two normalized representatives, including reflection. The dimension is therefore zero, and the normalized logarithms are rational.

Consequently the ratios generate a cyclic subgroup of the positive rationals. If its generator is $u/v>1$ in lowest terms and the span of the integral exponents is $l$, the two endpoints are $hv^l$ and $hu^l$ for a positive integer $h$. Thus $w\ge 2^l-1$. Even $l=7$ gives $w>100$, whereas at least eight distinct exponents require $l\ge7$. This establishes the size restriction without a search over exponent sets.

**Endpoints.** Some two distinct unordered pairs, allowing a repeated entry, have the same product. Otherwise all off-diagonal ratios are distinct by cross multiplication, so there are at least as many quotients as products. A nontrivial product equality takes the form
$$
 x(x+L)=(x+h)(x+k),\qquad 0<h\le k<L\le w.
$$
Hence $L-h-k\ge1$ and $a\le x=hk/(L-h-k)\le(w-1)^2/4$. We enumerate all positive starts up to this bound.

Say a pair repeats if its larger-to-smaller ratio also occurs on a different pair. Deleting an element incident with $i$ nonrepeating pairs loses at most $n$ products and at least $2i$ quotients. By minimality $2i<n$, so at least $\lfloor n/2\rfloor\ge5$ incident pairs repeat. For the pair $(a,a+j)$ any distinct representation must increase its larger entry by at least $(a+j)/\gcd(a,j)$. For $(b-j,b)$ the smaller entry must decrease by at least $(b-j)/\gcd(b,j)$. Thus each of
$$
 a+j\le(w-j)\gcd(a,j),\qquad b-j\le(w-j)\gcd(b,j)
$$
must hold for at least five indices $1\le j\le w$, with possibly different index sets.

## 8. Choosing the largest prime

Some member exceeds one. Let $p$ be the largest prime dividing any member. Section 5 implies $4p\le w$. For every candidate prime $p$ up to $\lfloor w/4\rfloor$, form a pool of all integers in $[a,b]$ having no prime factor greater than that prime. The pool includes one if present. Repeatedly delete multiples of any prime with fewer than five multiples left. These deletions preserve a minimal witness with the specified largest prime. Discard a pool missing an endpoint or having fewer than ten elements or fewer than five multiples of $p$.

Write $A=C\cup E$, where $E$ consists of the multiples of $p$ in $A$. Choose every subset $E$ of the surviving multiples with $m=|E|\ge5$, including the endpoints divisible by $p$. Keep only choices for which the other rows, the surviving nonmultiples, can bring the total to ten. Force both endpoints throughout. Here $C$ and $E$ consist of integers. Products and quotients of sets are taken element by element.

Put $H=|EE|$ and $F(C)=2|C/E|-|CE|$. A necessary condition is
$$
                         F(C)<H. \tag{3}
$$
Indeed $C/C$, $C/E$ and $E/C$ have zero, negative and positive $p$-adic valuation, respectively. Also $|CC|\le|C/C|$ by minimality, with both quantities zero for $C$ empty. Thus
$$
 0<|AA|-|A/A|\le |CC|-|C/C|+H-F(C)\le H-F(C).
$$
No condition on the relative valuations of the members of $E$ is needed.

## 9. A lower bound for every completion

List $E=\{e_1,\ldots,e_m\}$. To add a row $x$ to the already selected rows $B$, let $P(B)$ be the set of indices $j$ with $xe_j\in BE$, and $R(B)$ the indices with $x/e_j\in B/E$. Each row has distinct entries in each table. Hence
$$
           F(B\cup\{x\})-F(B)=m+|P(B)|-2|R(B)|. \tag{4}
$$
A collision $xe_j=ye_k$ records index $j$ in $P(\{y\})$ and index $k$ in $R(\{y\})$, since $x/e_k=y/e_j$.

Place the forced rows $B_0$ first and order the optional rows. For the row $x$ let $U_x$ contain all preceding rows, including any that might be skipped. For a subset $S$ of the column indices put
$$
 T_x(S)=\bigcup_{y\in U_x,\ P(\{y\})\subseteq S} R(\{y\}),\qquad
 L_x=m+\min_{S\supseteq P(B_0)}\bigl(|S|-2|T_x(S)|\bigr).
$$
For every possible $B$ at this row, $P(B)$ contains $P(B_0)$ and $R(B)\subseteq T_x(P(B))$. Using $S=P(B)$ as a candidate in the minimum proves that (4) is at least $L_x$. To compute $T_x$, start with unions for exact product masks. For each column in turn, merge into every mask containing it the set stored at the mask with that column removed. After the last column all submasks have contributed.

At a node with selected rows $B$ and undecided rows $U$, every completion has value at least
$$
                        F(B)+\sum_{x\in U}\min(0,L_x).
$$
Reject the node if this is at least $H$ or if ten elements can no longer be reached. Otherwise branch on omission and inclusion. Any ordering is valid since $U_x$ was defined relative to that ordering. At a terminal node test the five-multiple condition for every prime in the pool. Then count the distinct unordered products including squares and the distinct larger-to-smaller ratios. If the latter count is $r$, the number of ordered quotients is $1+2r$.

## 10. Finite calculation

The program uses a pair of reduced positive integers for each quotient, encoded as $65536u+v$ for $u/v$ in lowest terms. The endpoint bound gives $b\le2550$, so this encoding is injective, and products and quotient keys fit in signed 32-bit integers. Row sets use 128 bits. The program stops on exceeding the limits of 127 nonmultiple rows or 15 multiple rows. Each interval has at most 101 elements. The enumeration totals use 64-bit counters.

The table groups the widths into disjoint ranges. The first column of counts records intervals satisfying both endpoint tests. A table corresponds to a fixed interval, prime and choice of $E$. Nodes include all recursive calls, including immediate rejections. Leaves are terminal calls passing (3) and the size test. The last column counts direct comparisons after the prime test.

| Widths | Intervals | Tables | Nodes | Leaves | Tests |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1–10 | 1 | 0 | 0 | 0 | 0 |
| 11–20 | 71 | 2 | 18 | 0 | 0 |
| 21–30 | 222 | 185 | 13,669 | 224 | 161 |
| 31–40 | 427 | 1,033 | 239,449 | 10,747 | 7,515 |
| 41–50 | 704 | 5,370 | 3,389,236 | 213,250 | 92,296 |
| 51–60 | 1,043 | 14,703 | 17,567,917 | 1,262,488 | 492,007 |
| 61–70 | 1,410 | 34,274 | 82,582,528 | 6,163,389 | 1,952,231 |
| 71–80 | 1,876 | 88,383 | 300,527,475 | 24,878,058 | 12,026,462 |
| 81–90 | 2,394 | 123,553 | 753,578,445 | 65,956,617 | 38,248,026 |
| 91–100 | 2,906 | 311,343 | 5,662,913,341 | 490,435,464 | 247,945,487 |

The search stops with an exception if it finds more products than quotients. Every width was completed without such an exception. The reductions above show that some final comparison would detect any minimal witness of diameter at most 100. This proves the theorem.

The calculation uses the two accompanying files `layers.cs` and `layers.ps1`. From the entry directory run the PowerShell command in the [reproduction guide](../REPRODUCE.md). The [separate width table](Widths.md) gives all six output fields at each width. The program first compares the subset search against direct enumeration on 48 small tables, checking the retained subsets and both cardinalities. These small comparisons test the implementation. The exhaustive calculation over the stated range is the finite part of the proof.
