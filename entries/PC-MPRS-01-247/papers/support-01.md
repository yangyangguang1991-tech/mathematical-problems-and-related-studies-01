# A pure integer rule for the sign transition

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-247](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-247) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This supplement uses the notation of [the main paper](manuscript.pdf). The crossing is the first index where the normalized geometric mass exceeds the normalized Poisson mass. The [integer verifier](../rechecks/crossing.py) and its [output](../rechecks/crossing.txt) accompany the proof.

Let $q\ge2$ be a prime power and $r\ge1$. Let $a_0$ be the first positive integer $a\le r$ such that $W_{r+a}>0$. Define

$$
k=\left\lfloor\frac{a+(r\bmod2)}2\right\rfloor,\qquad t=2k,\qquad
 p=(a+1)/2,\qquad Q=q^k.
$$

Let $a_*$ be the first $a\ge1$ for which

$$
aQ+t-p>r. \tag{A}
$$

The left side strictly increases, including within each consecutive pair with common $k$. At $a=r$ it is at least $r$ with strict inequality since $k\ge1$.

**Theorem.** $a_0=a_*$ except for the following five pairs. The table gives the first index with strictly positive signed difference. The last index with strictly negative difference is $r+a_0-1$ in the original grid. No equality is possible by the rationality argument in the main paper.

| $q$ | $r$ | $a_*$ | $a_0$ |
|---:|---:|---:|---:|
|3|3|1|2|
|2|6|4|3|
|3|6|2|3|
|7|7|1|2|
|2|50|6|7|

Consequently the sum of positive parts in the companion formula (4) is simply $\sum_{a=1}^{a_0-1}(T_a-h_a)$. This locates the exact crossing without any comparison of transcendental numbers.

## 1. Uniform tail control

We first consider $r\ge256$, and also the range $r\ge30,\ q\ge64$. Put $\epsilon=r\bmod2,\ b=\lfloor r/2\rfloor+1,\ \nu=2-\epsilon$, $\eta=q^{-(r-2)/6}$. With $M=\sum_{d\ge b}q^{-d}$ and $\tilde\delta_{2d}=q^{-d}/(2d)$ for $d\ge b$, the proof of (6) in the main paper gives explicitly

$$
\sum_{j}j|\delta_j-\tilde\delta_j|
 \le 2\sum_{j>r}q^{-2j/3}
       +2\sum_{d\ge b}q^{-3d/2}
       +\sum_{d>r}q^{-d}
 \le12q^{-2(r+1)/3}\le12M\eta.
$$

Indeed the three geometric series are bounded by $6,4,2$ times $q^{-2(r+1)/3}$. Thus $\Delta'(1)\le 2M$, $U\le2M/(r+1)<1/2$, and $\Lambda\le2U$. Moreover $M\le\eta$. The first moment of the nonnegative difference $Q_j-\delta_j$ is $\Lambda\Delta'(1)\le8M^2/(r+1)\le M\eta$. Both sequences start after $r$, hence

$$
\sum |Q_j-\tilde\delta_j|\le13M\eta/(r+1).
$$

Let $Y=\nu+2Z$, where $\Pr(Z=i)=(1-q^{-1})q^{-i}$ for $i\ge0$, and $\mu=EY=\nu+2/(q-1)\le4$. The mass of $\tilde\delta$ is $M E[1/(r+Y)]\ge M/(r+4)$. Normalization costs at most twice the absolute difference divided by this mass in full $\ell^1$, hence half that in total variation. The tail after $r+a$ drops exactly $k$ initial sites. With $A_t=E[r/(r+Y+t)]$,

$$
\left|T_a-\frac{A_t}{Q A_0}\right|
 \le 15\eta <\frac1{16r^3}. \tag{B}
$$

Here $13(r+4)/(r+1)<15$ for $r\ge30$. For the strict last inequality check $240r^3 2^{-(r-2)/6}<1$ at $r=256$ and $240r^3 2^{-(r-2)}<1$ at $r=30$. Both left sides decrease thereafter in their respective ranges.
## 2. An exact comparison on a half-integer lattice

Set $h_a=\sum_{i=1}^a (r+i)^{-1}$ as in the companion paper and $B=(a/h_a)A_t/A_0$. The sign of $h_a-A_t/(QA_0)$ equals that of $aQ-B$.

The ratio $A_t/A_0$ is the expectation of $(r+Y)/(r+Y+t)$ with weights proportional to $1/(r+Y)$. In the tilted law the mean of $Y$ is at most $\mu$, since the weights are decreasing. Concavity, monotonicity and $Y\ge\nu$ give

$$
\frac{r+\nu}{r+\nu+t}\le \frac{A_t}{A_0}\le\frac{r+\mu}{r+\mu+t}.
$$

For uniform $J$ in $1,\ldots,a$, the harmonic mean gives

$$
r+p-\frac{a^2-1}{12(r+1)}\ \le\ a/h_a\ \le\ r+p.
$$

Indeed $R=r+p,\ X=J-p$ give $E(1/(R+X))=1/R+E[X^2/(R+X)]/R^2$, with $EX^2=(a^2-1)/12$. Combining,

$$
\frac{t(t+\nu-p)}{r+t+\nu}-\frac{a^2-1}{12(r+1)}
 \le B-(r-t+p)
 \le\frac{t(t+\mu-p)}{r+t+\mu}. \tag{C}
$$

If $t=0$, then $a=1$, $Q=1$. The comparison sign is negative with ample margin, and (A) fails. If $aQ>2r$, then (A) holds and
$h_a-1/Q\ge a/(2r)-a/(2r+1)>1/(16r^3)$,
so the sign is positive. Suppose now $t>0,\ aQ\le2r$. We claim that the shift in (C) lies in $[1/(4r),7/16]$.

* For $a\ge4$, use $t\ge a-1,\ t+\nu-p\ge(a-1)/2,\ r+t+\nu\le3r$ to lower-bound the shift by $(a-1)(a-3)/(12r)\ge1/(4r)$. For $a=1,2,3$ and $t>0$, $t\ge2,\ t(t+\nu-p)\ge2,\ t+\nu\le6$, so it is at least $2/(r+6)-2/(3(r+1))>1/(4r)$.
* For the upper bound $t\le a+1,\ t+\mu\le a+4$, hence it suffices to bound $(a+1)(a+7)/(2r)$. If $r\ge256$ and $a\le11$, this is at most $216/512<7/16$. For $a\ge12$, $2r\ge aQ\ge a2^{\lfloor a/2\rfloor}$ and $(a+1)(a+7)\le 3a2^{\lfloor a/2\rfloor}/8$. The latter holds at 12 and 13 and persists in steps of two since the left side grows by a factor below two. For $30\le r<256,\ q\ge64$, the restriction $aQ\le2r$ forces $a\le3$. If $a=1$, the bound is at most $16/60$, while $a=2,3$ force $r\ge64$ and give at most $40/128$.

Now $aQ-(r-t+p)$ belongs to $\tfrac12\mathbb Z$. The strictly positive shift in (C) is bounded away from $1/2$, so $aQ-B$ has absolute value at least $1/(4r)$ and is positive precisely in (A). In particular equality in the unshifted test gives a negative sign. Multiplication by $h_a/(aQ)\ge1/(4r^2)$ gives a margin $1/(16r^3)$ in the tail comparison. By (B) the actual sign agrees. This proves the rule in both ranges covered by Section 1.

## 3. Large alphabet and small r

Suppose now $q>10(r+1)+1$. For all $d\ge1$ we have $dI_q(d)\ge q^d/2$. Indeed the proper divisors contribute at most $2q^{d/2}$ for $d\ge4$, and $d\le3$ follows directly. Hence $\Lambda\ge\delta_{2b}\ge q^{-b}/(4b)$. Also

$$
\sum_{j>2b}\delta_j
 \le \sum_{j>2b} \frac{2q^{-\lceil j/2\rceil}}{j}
 \le \frac{4q^{-b}}{(q-1)(2b+1)}.
$$

For $r\ge2$, summing $2q^{-\lceil j/2\rceil}/j$ in pairs starting at $j=2b-1$ with each denominator bounded below by $r+1$ on $j>r$ gives $U\le4q^{-b}/((r+1)(1-q^{-1}))\le2q^{-b}$ in the present range. For $r=1$, use $\delta_2=q^{-1}/2$ and the last display for the remaining tail to obtain the same bound. Using $0\le(\Lambda-U)/\Lambda\le U\le 2q^{-b}$ gives $T_{2-\epsilon}\le 10/(q-1)<1/(r+1)$. Thus $W_{r+2-\epsilon}>0$. For even $r$ we also need the sign at $a=1$. Then $\delta_{r+1}\le 2q^{-b}/(r+1)$ alone would not suffice. For $r\ge4$ each proper divisor of the odd integer $r+1$ is at most $r/2-1$, by direct check for $4,6$ and by $(r+1)/3\le r/2-1$ for $r\ge8$. Hence $\delta_{r+1}/\Lambda\le 8b/((r+1)q)<1-h_1$. When $r=2$, $\delta_3=q^{-2}/3,\ \delta_4=q^{-2}/4$, so $\delta_3/\Lambda\le4/7<2/3=1-h_1$. The crossing occurs at $2-\epsilon$, as in (A).

## 4. The finite certificate

The remaining ranges are $1\le r\le29,\ 2\le q\le10(r+1)+1$ and $30\le r\le255,\ 2\le q\le63$. The integer-only verifier checks every integer $q$ in these ranges, amounting to $4640+14012=18652$ pairs. The recurrence $d I_q(d)=q^d-\sum_{e\mid d,e<d}e I_q(e)$ uses only integral arithmetic. No assertion about finite fields of non-prime-power size is used. The additional case for an alphabet of six letters is recorded separately below.

The scale is $s=S q^b,\ S=2^{128}$. For $r<j\le m=2r+100$, sum $\lfloor s\delta_j\rfloor$ for a lower bound on $sU$. Add $m-r$ for discarded fractions and round up the upper tail $4s q^{-m/2}/((m+1)(q-1))$ from Section 3. This gives integer bounds $0<U_-\le sU\le U_+<s,\ U_+\le3S$ checked per instance. Starting with those bounds, compute successive scaled exponential terms by multiplication by $U_-$ or $U_+$, division by $ks$, and rounding down or up as appropriate. After degree 54 the omitted terms have scaled sum at most $6S/55!<1$ by $U<1$. This encloses $s\Lambda$.

Finally $W_{r+a}=\sum_{r<j\le r+a}\delta_j-\Lambda(1-h_a)$. The verifier compares rigorous enclosures of the two terms. The first uses the same scaled floors up to $r+a$ and error bound $a$ in scale $s$. For $h_a$ use floors in scale $S$ and error bound $a$ in that scale. It checks a strict negative sign at each preceding index and a strict positive sign at the returned one. A failed separation would raise an assertion. All comparisons succeeded.

For integer alphabets the necklace argument in Section 6 of the main paper applies. Include the additional row $(6,12,2,3)$ in that case. The [second supplement](support-02.md) uses the exact crossing to compute higher terms.
