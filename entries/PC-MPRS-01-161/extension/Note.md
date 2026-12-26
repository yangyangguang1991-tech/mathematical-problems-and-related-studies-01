# The first balanced meeting for multipliers one above a power of two

Yang-Guang Yang · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544)

Mathematical Problems and Related Studies, Volume I · [PC-MPRS-01-161](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-161) · v1.0.0

[Local article](../papers/manuscript.pdf) · [Exact calculation](verify161.py) · [Expected output](expected.txt)

**Abstract.** For $q=2^m+1$ with $m\ge5$, adjacent inputs first admit a balanced meeting at time $4m-1$, in exactly one residue class. There is just one further class through time $5m-4$. A backward recursion and a tail estimate give the asymptotic probability $5/(2(q-1)^4)+O(m^4/(q-1)^5)$. We also give a finite search for any fixed bound on the common odd count, for odd multipliers $q\ge3$ and nonzero integer offsets.

**Attribution.** The time $4m-1$ witness for this family, including an explicit starting integer, is in [cassian_mahler, Section 4](https://rstation.ai/r/collatz/posts/206). The post also gives an upper bound of order $(\log q)^2/q^2$ for this family. We use its construction and determine the first two classes and the leading constant. The general existence question is [Omar Javier Said Duran, Question 7.3](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8). The affine equation is based on his Theorem A. Theorems 1 and 2 of [PC-MPRS-01-160](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-160) give the same classes and leading constant. They cover times through $5m-3$ and all times at weight at most four. Here we give a separate proof through $5m-4$. Probabilities refer to independent fair binary digits, or equivalently to Haar probability on the 2-adic integers. Every finite residue condition that occurs has positive integer representatives.

## 1. Meeting words

For an odd integer $q\ge3$, let $T(z)=z/2$ on even integers and $T(z)=(qz+1)/2$ on odd ones. A balanced meeting of $X$ and $X+1$ means equality of both the current values and the accumulated numbers of odd departures. Suppose the first such time is $n$. The last parities must differ, by injectivity on each branch. Let $k$ be the common odd count, necessarily positive. List the positions of the odd steps from zero, calling the path with the later last odd step $A$ and the other $B$. Put
$$
 a_1<\cdots<a_k=n-1,\qquad b_1<\cdots<b_k=t,\qquad
 S_A=\sum_{i=1}^k 2^{a_i}/q^i,
$$
and similarly for $S_B$. If $A$ starts at $X$ put $c=1$, otherwise $c=-1$. Iterating the affine rules gives
$$
                    S_A-S_B=c. \tag{1}
$$
For a general pair the same formula uses the starting value on $B$ minus that on $A$.

A prescribed parity word of length $n$ fixes exactly one residue modulo $2^n$. After $j$ steps changing the input by $2^j$ preserves the prefix and changes the current value by $q^l$, where $l$ is the number of odd steps in the prefix. This increment is odd. Thus the next bit is free. Equivalently the class is $-S_A$ modulo $2^n$, since the denominator is odd and $2^nT^n(X)=q^k(X+S_A)$ for the input to $A$. Hence (1) is sufficient for realization and equality. A positive representative can always be chosen. The probability $L_q$ is the sum of $2^{-n}$ over the disjoint first-meeting classes.

Reducing $q^k$ times (1) modulo $q$ gives $\operatorname{ord}_q(2)\mid a_k-t$. This obstruction is also given in the cited rStation post. When $q=x+1$, $x=2^m$, the order is $2m$. It divides $2m$ and no positive exponent at most $m$ works, by size.

## 2. The two early classes

**Theorem.** Let $m\ge5$, $x=2^m$ and $q=x+1$. Through time $5m-4$ there are precisely two first balanced meeting classes for adjacent starts. They occur at $4m-1$ and $4m+1$, one at each time, both with four odd steps on each path. As $m$ tends to infinity,
$$
             L_q=\frac{5}{2x^4}+O\!\left(\frac{m^4}{x^5}\right). \tag{2}
$$

**Reverse recursion.** Read the pairs of positions from last to first. Start with $R=0$ and on reading a pair $(a,b)$ replace
$$
                 R\longleftarrow (R+2^a-2^b)/q. \tag{3}
$$
After all pairs this gives $S_A-S_B=c$. Every intermediate value must be integral. Indeed, starting with $c$ and solving (3) for the preceding value preserves integrality. The two positions must strictly decrease in their respective lists. There is no assumed bound on their number.

In our time window the last position on $A$ is at most $5m-5$. Its gap from the last position on $B$ is $2m$ or $4m$ by Section 1. Write the last pair as $(4m+d,2m+d)$ or $(4m+d,d)$, respectively. In either case $d\le m-5$. Subtract $d$ from all positions and divide every $R$ by $2^d$. Write $i,j$ for the shifted positions and $F$ for the resulting value. Then
$$
 F_{\rm next}=(F+2^i-2^j)/q,\qquad 2^i-2^j\equiv -F\pmod q,
 \qquad F_{\rm end}=c\,2^{-d}. \tag{4}
$$
The congruence is necessary since every normalized value has denominator a power of two. For the search relax the lower bound $-d$ on both positions to $5-m$. We restore the actual bound at the end.

**Small differences.** Reduce $2^e$ modulo $q$ to the signed power $(-1)^s2^v$ where $e=ms+v$ and $0\le v<m$. Write $C=-F(-1)$ when the current normalized value is the polynomial $F(x)$. Since $x\equiv-1\pmod q$, this is the target in (4). The possible absolute values, including the other gap case, are
$$
                  0,1,2,3,4,5,7,10,12. \tag{5}
$$
Here is an explicit rule for listing all successors. For nonzero $C$, a difference of the two signed powers congruent to $C$ is either $C$ itself or has magnitude $x+1-|C|$. In the latter case, for $m\ge6$ this exceeds $3x/4$, so both magnitudes must be $x/2$ and $|C|=1$. For $m=5$ the only possible magnitudes above $20$ are $24$ and $32$, and $24$ would require $|C|=9$. The case $|C|=1$ occurs only at rows 16 and 17. There the first exponent must be below 2, so the required positive power $x/2$ is impossible, including for negative exponents.

For an exact nonzero difference at most 12 in magnitude both powers have magnitude at most 16. Indeed, a larger magnitude would be at least 32 and the difference at least 16. For $5-m\le e<0$ the signed representative is $-2^{m+e}$, of magnitude at least 32. Thus it suffices to use the signed values
$$
        \pm1,\ \pm2,\ \pm4,\ \pm8,\ \pm16.
$$
For the value $2^v$ take exponents $v+2ms$ and for $-2^v$ take $v+m+2ms$, with $s\ge0$, keeping only exponents strictly smaller than their predecessors. For $C=0$ the exponents agree modulo $2m$.

These rules also give a short direct check of the table. For each source row $(i,j,F)$ and each signed value $U$ in the list, keep $U$ if $U-C$ is also on the list. Take every lift of $U$ below $i$ and every lift of $U-C$ below $j$. For a retained pair $(i',j')$ use $2^{ms+v}=2^v x^s$ in (4) and divide by $x+1$. This verifies the polynomial in each successor row. For zero target use the equal-residue rule instead.

The gap $4m$ starts with $(4m,0)$, giving $F=(x-1)(x^2+1)$ and $C=4$. This is not terminal since $F$ has an odd divisor greater than one. No next pair is possible because its second exponent would be negative.

## 3. Exhausting the gap of $2m$

In each row the positions refer to the pair just read. The value $F$ is the result of this step. The last column lists the row numbers of all possible next pairs from the relaxed search. A dash means that no pair is possible. At row 16 the integer $z$ ranges over $5-m\le z<0$, an empty range when $m=5$.

| Row | $i$ | $j$ | $F$ | $C$ | Successors |
| ---: | ---: | ---: | ---: | ---: | :--- |
| 1 | $4m$ | $2m$ | $x^2(x-1)$ | $2$ | 2, 3, 4, 5, 6, 7 |
| 2 | $2$ | $1$ | $x^2-2x+2$ | $-5$ | — |
| 3 | $2m+2$ | $1$ | $x^2+2x-2$ | $3$ | 8 |
| 4 | $0$ | $m$ | $(x-1)^2$ | $-4$ | — |
| 5 | $2m$ | $m$ | $x^2-x$ | $-2$ | 9, 10 |
| 6 | $m+1$ | $m+2$ | $x^2-2x$ | $-3$ | 11, 12 |
| 7 | $3m+1$ | $m+2$ | $3x^2-4x$ | $-7$ | 13, 14, 15 |
| 8 | $2$ | $0$ | $x+1$ | $0$ | 16 |
| 9 | $m$ | $0$ | $x-1$ | $2$ | — |
| 10 | $1$ | $2$ | $x-2$ | $3$ | — |
| 11 | $m$ | $1$ | $x-2$ | $3$ | 17 |
| 12 | $0$ | $2$ | $x-3$ | $4$ | — |
| 13 | $0$ | $3$ | $3x-7$ | $10$ | — |
| 14 | $2m$ | $3$ | $4x-8$ | $12$ | 18 |
| 15 | $m+3$ | $m$ | $3x$ | $3$ | 19 |
| 16 | $z$ | $z$ | $1$ | $-1$ | — |
| 17 | $2$ | $0$ | $1$ | $-1$ | — |
| 18 | $4$ | $2$ | $4$ | $-4$ | — |
| 19 | $2$ | $0$ | $3$ | $-3$ | — |

For example, at row 7 the target is $-7$. The ordered signed powers giving this difference are $(1,8)$ and $(-8,-1)$. The first pair permits $i=0,2m$ and $j=3$, and the second permits $i=m+3$ and $j=m$. These give rows 13, 14 and 15 by (4). At row 8 the congruence $i\equiv j\bmod 2m$ and the bounds $5-m\le i<2$, $5-m\le j<0$ force $i=j$. This gives row 16.

All values in the table are positive, so $c=1$. A terminal value must be a power of two. Rows 1 through 15 each have an odd factor greater than one, as is seen by removing the powers of two from the displayed polynomials at $x=2^m$. Row 19 fails for the same reason. Rows 16 and 17 require $d=0$, which excludes the negative position at row 16. Row 18 requires $d=-2$. The two surviving paths meet the lower bound $-d$ on shifted positions. Reading rows $18,14,7,1$ and $17,11,6,1$ in that order and adding $d$ gives the two pairs below.

## 4. Realization and mass

The earlier pair is
$$
 A=(2,2m-2,3m-1,4m-2),\qquad B=(0,1,m,2m-2).
$$
These lists satisfy (1) by
$$
 3q^3+(x^2/4-2)q^2+(x^3/2-x)q+(x^4-x^2)/4=q^4.
$$
Thus the first time is exactly $4m-1$ and the first layer has one residue. The starting integer given in [cassian_mahler, Section 4](https://rstation.ai/r/collatz/posts/206) is $4x^3-17x^2/4+4x-4$. Indeed, multiplying this integer by $q^4$ and adding the integer word sum $q^4 S_A$ gives $(x^4/2)(8x^3+47x^2/2+22x+7)$.

A different pair is
$$
 A=(2,m,m+1,4m),\qquad B=(0,1,m+2,2m).
$$
Here $3q^3+(x-2)q^2-2xq+x^4-x^2=q^4$. This gives a first meeting at $4m+1$, since after any earlier balanced meeting all subsequent parities would agree. The classes are disjoint. This proves
$$
              L_q\ge 2^{-(4m-1)}+2^{-(4m+1)}
                    =\frac{5}{2x^4}. \tag{6}
$$
The restriction $m\ge5$ matters. At $q=17$, the lists $(3,7,9,12)$ and $(0,1,2,4)$ already give a meeting at time 13.

## 5. The probability tail

We give the counting argument to make the upper bound independent of other entries. The prediction rule is the one used in [PC-MPRS-01-154](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-154) and [PC-MPRS-01-147, Section 2](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-147). We may take $q\ge65$ for this asymptotic estimate.

After a prefix, the two values have an affine relation $y=\lambda z+D$, with $\lambda$ a power of $q$ whose exponent is the difference of the counts. In increasing count order $D$ is integral, and if the counts differ it is nonzero. Indeed, on clearing the powers of two in the affine relation the last odd step of the higher count gives the only term nonzero modulo $q$. In a live tie of counts the values must differ. Thus we can orient the relation with $D>0$, allowing a negative exponent in $\lambda$. This orientation depends only on the parity prefix. Put
$$
 Z=\max(D/\lambda,-D),\qquad w=qZ,\qquad H=\max(1,w).
$$
The maximum is invariant under exchanging the paths. If $i,j$ are the parities of $z,y$, the unreoriented next relation has
$$
 \lambda'=q^{j-i}\lambda,\qquad 2D'=q^jD+j-\lambda'i,\qquad
              2Z'\ge q^i Z-i .
$$
For $0<Z<1$, the positive orientation has $\lambda=q^h$ with $h\ge1$ and integral $D$, since in the reverse count order $D/\lambda$ would be a positive integer. Thus if $w<1$ then $h\ge2$. In the range $0<w\le3/2$ an even choice $i=0$ gives $0<2w'\le w+1/q$, by substituting $\lambda'=q^{h+j}$.

Predict $i=1$ when $4/5\le w\le3/2$ and zero otherwise. Record an error when the prediction fails. Always $2H'\ge H$. This follows from the displayed bound for $Z'$ if $i=0$ or $w>2$, and from $H'\ge1$ in the remaining case.

* When $w>3/2$ and $i=1$, we have $2H'\ge q(w-1)\ge(q/3)H$.
* When $0<w<4/5$ and $i=1$, use $h\ge2$ and $2Z'\ge-2D'=q^{h-1+j}(1-w)-j$. Hence $2H'\ge(q/3)^2H$.
* An error with $i=0$ in the predicted odd range makes $0<w'<4/5$. Subsequent even choices remain there and cannot absorb. Pair this error with the next odd choice, of the preceding kind. Such pairs are disjoint.

Immediately before absorption the paths in count order differ by one in count and must take an odd and an even step respectively. Their relation is $y=qz+1$, giving $w=1$. Thus the last prediction is correct. Starting at $H=q$ and multiplying through the first $n-1$ steps yields $2^{n-1}\ge q(q/3)^e$ for $e$ errors. Each error word determines the input residue, since the selected arm is known from the past and its next parity determines the next input bit.

Put $v=1/m$ and $\beta=\log(1/v)/\log(q/3)$. The number of first classes at time $n$ is at most
$$
 \sum_{q(q/3)^j\le 2^{n-1}}\binom{n-1}{j}
 \le (1+v)^{n-1}(2^{n-1}/q)^\beta.
$$
The inequality uses $v^{-j}\le (2^{n-1}/q)^\beta$ on the indicated range. After multiplication by $2^{-n}$, the majorant has consecutive ratio $(1+v)2^{\beta-1}\to1/2$. By Sections 2–4 the contribution before $n_0=5m-3$ is exactly $5/(2x^4)$. Sum the majorant from $n_0$. At this point $(1+v)^{n_0-1}\le\exp(5)$ and
$$
 (2^{n_0-1}/q)^\beta\le m^{4+O(1/m)}=O(m^4).
$$
Since $2^{-n_0}=8/x^5$, the geometric tail is $O(m^4/x^5)$. This proves (2), and in particular $q^4 L_q\to5/2$.

## 6. A finite search at fixed weight

Here $q\ge3$ is any odd integer and the offset $c$ is any nonzero integer. Use the two given lists in input order for the search. For a necessary bound, orient them temporarily so the last odd position on $A$ is later. Put $r=\operatorname{ord}_q(2)$. Then (1), $b_i\le t-k+i$ and $t\ge k-1$ give
$$
 2^{r+k-1}\le |c|q^k+\frac{q^k-2^k}{q-2},\qquad n\ge k+r . \tag{7}
$$
Indeed the final term on $A$ alone is at least $2^{t+r}/q^k$ and the entire sum on $B$ is at most $2^{t-k+1}(q^k-2^k)/(q^k(q-2))$. Thus (7) bounds the required weight even when there is no upper cutoff on time.

For completeness the time of any first meeting of weight $k$ satisfies
$$
              2^{n-1}\le |c|(q+1)^k\prod_{j=1}^{k-1}(1+q^j). \tag{8}
$$
At any prefix set $R=c-S_{A,\mathrm{prefix}}+S_{B,\mathrm{prefix}}$, using input order, and let $M$ be the larger count. Then $q^M R$ is integral. If $R=0$ and counts differ, reduction modulo $q$ leaves a unique nonzero term, impossible. Equal counts and $R=0$ give absorption. Therefore before any event at position $p$ with at least one odd step, $R$ is nonzero and $q^M R$ is divisible by $2^p$ by (1). In particular $2^p\le q^M|R|$. A term of rank $i$ at that event changes $R$ in absolute amount by at most $q^{M-i}|R|$. The factor for simultaneous terms is bounded by the product of the corresponding factors $1+q^{M-i}$, using $M$ before the event for both terms.

For the first occurrence of each rank $i$ on either arm, the factor is $1+1/q$. For its other occurrence it is at most $1+q^{k-i}$. In a tie, designate one as first. Before the final step all first occurrences have appeared and only the second occurrence of rank $k$ is missing. At this stage $|R|=2^{n-1}/q^k$. Multiplication gives (8).

The [program](verify161.py) uses a more direct termination argument. Hold $k$ fixed and store the integer $q^k R$. If it is nonzero let $H$ be its exponent of two. If only one path has an odd departure at the next event, say at position $p$, its contribution is an odd multiple of $2^p$. All later terms vanish modulo $2^{p+1}$, so $H=p$. Two simultaneous odd departures can occur only at an earlier position, since their signed contribution divided by the power of two at that position is even. Enumerating these options above the previous position gives finite branching and depth at most $2k$. A zero residual terminates the branch, as proved above. Conversely each accepted pair gives a realizable class by Section 1. The search concerns first meetings only.

## 7. Checks and limitations

Run `python verify161.py` with Python 3.11 or later. The checks include all odd multipliers from 3 through 1001 for $c=1$ and $1\le k\le5$. The totals of first classes, counted separately by multiplier and time, are $8,20,47,228,1036$ in order of weight. The [output](expected.txt) gives the individual counts. For offsets $-3,1,2,4$ and odd multipliers from 3 to 21, direct enumeration through eleven steps agrees with the search for common odd counts at most four. For $5\le m\le8$ a separate calculation enumerates all prefixes before the final $2m$ steps. The arm ahead in count must halve throughout this last block, so those halvings determine the remaining input digits. This checks minimality and uniqueness of the earliest class without using a weight cutoff. For every $5\le m\le48$ a second enumeration starts from every possible last pair through time $5m-4$. It uses (3) on the original positions, with no symbolic table or weight cutoff. It tests both signs and replays the resulting pairs of orbits.

The general existence question still quantifies over unbounded weights. Neither (7) nor (8) supplies a bound on the least possible weight in terms of the multiplier when a meeting exists. Formula (2) concerns one infinite family of multipliers.
