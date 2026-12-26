# The signed minorant at exponent 0.525

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-228](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-228) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The [main paper](manuscript.pdf) uses a different distribution estimate for its main results. This note examines an alternative based on the assertion of Alweiss and Luo. We compare the parameter ranges, give examples where literal steps in the construction fail and prove two estimates for nonprincipal characters. A reconstruction of the full sieve remains open here. The examples concern intermediate identities and do not disprove the theorem.

## 1. Which version supplies the hypothesis?

See Ryan Alweiss and Sammy Luo, *Bounded gaps between primes in short intervals*, [preprint](https://arxiv.org/abs/1707.05437v1), [journal article](https://doi.org/10.1007/s40993-018-0109-y) and [accepted manuscript](https://dspace.mit.edu/handle/1721.1/131478). Page numbers for the accepted manuscript refer to the printed pages. The PDF has an additional cover.

Theorem 2.3(iii) on p. 8 allows $x^{0.525}\le z\le x$ and $Q\le zx^{-0.525+\epsilon}$. Remark 2.5 of the accepted version gives $-Y(n)\ll\tau(n)^B$. Together with $Y\le\mathbf1_{\mathbb P}$ this suffices for the weighted errors in the main paper. If the rough support of Definition 1 holds for every term, every prime factor of a supported integer is at least $x^{2\delta-1}$ and, for fixed $\delta>0.524$, the divisor bound even gives $|Y(n)|=O(1)$ on $n\asymp x$.

Lemma 5.10(ii) of the preprint uses the modulus exponent $\theta$ in two inequalities. On p. 26 of the accepted text the conditions are $\beta\le(1-\delta)/2$ and $\gamma\le(1+3\delta-4\alpha^*)/8-\epsilon$. This change resolves the issue with those two bounds.

On p. 18 the text first obtains

$$
 Q\le\min(x^{4\delta-2-\eta},zx^{-\delta-\eta}),
$$

then writes $Q\le zx^{-0.525-\eta}$ and asks for $\delta<0.525-\epsilon$. Section 5.1 takes $\delta\ge0.525$. These last two conditions on $\delta$ are incompatible. With $z=x^{0.525}$ the first displayed minimum allows $Q=x^c$ if $\delta=0.525-\sigma$, $0<\sigma<0.001$ and $0<c,\eta<\sigma/4$. This substitution still requires sufficient sieve estimates and a positive remainder for the smaller $\delta$.

If $c<2\delta-1$ and rough support holds, every supported integer is coprime to every modulus in the range. An induced character therefore agrees there with its primitive character. For a conductor $d$,

$$
 \sum_{q\le Q,\ d\mid q}1/\varphi(q)\ll(\log x)/\varphi(d)\ll(\log x)^2/d
$$

by $\varphi(dm)\ge\varphi(d)\varphi(m)$ and the reciprocal sum in the [Timofeev note](support-03.md). An error $Dz(\log x)^{-A}$ on a dyadic conductor block $d\asymp D$ thus suffices after increasing $A$ and summing the blocks.

## 2. Checks on the decomposition

**The direction of Buchstab's identity.** Write $\psi(n,w)$ for the indicator that no prime below $w$ divides $n$. Use a consistent convention at the endpoints. On pp. 25–27 put $w_0=x^{2\delta-1}$, $w(p)=x^{\nu(\alpha)}$ for $p=x^\alpha$, where

$$
 h=\left\lceil\frac{1/2-\alpha}{2\delta-1}\right\rceil,\qquad
 \nu(\alpha)=\min\left(\frac{2(\delta-\alpha)}{2h-1},\frac{36\delta-17}{19}\right)
 \quad(0\le\alpha<1/2).
$$

At $\delta=0.525$, $\alpha=0.052$ one has $h=9$ and $\nu=0.946/17>0.0556$. Take primes $p\asymp x^{0.052}$, $p'\asymp x^{0.053}$, and a prime $R$ strictly between $x/(2pp')$ and $x/(pp')$, using the prime number theorem. For large $x$ the strict inequalities persist at $\alpha=\log_x p$. For $n=pp'R$, the first expansion subtracts $\psi(p'R,p)=1$. The next displayed formula subtracts $\psi(p'R,w(p))=0$ and its sum over $w(p)\le p_2<p$ is empty. The only other possible outer prime is $p'$, for which $p<w(p')$ and both subtracted terms vanish. Thus the printed second expansion has right side one and left side zero. Replacing $w(p)$ by $\min(p,w(p))$ fixes the direction pointwise. For the split defining $c_2$ a convention is also needed when $p_1p_2\ge x^{1/2}$, for instance $w(p_1p_2)=0$ as in [Kumchev, p. 17](https://tigerweb.towson.edu/akumchev/a12.pdf#page=17).

**When the remaining integer is prime.** On p. 28 put $n=mp_1p_2$, $\alpha_j=\log_x p_j$. The assertion of primality of $m$ under $\psi(m,p_2)=1$ cannot include regions C and D. In C take exponents $(0.20,0.10)$ and let $m$ have prime factors of exponents near $0.34,0.36$. In D take $(0.38,0.119)$ and remaining exponents near $0.24,0.261$. The factors can be chosen in fixed proportional intervals with $x/2<n<x$. Both remaining factors exceed $p_2$. For A, B, E and F the inequalities give $\alpha_1+3\alpha_2\ge1$, so $m<p_2^2$ and $m>1$ suffices for the claimed primality. The precise exponent of the exchanged factor is $\log_x n-\alpha_1-\alpha_2$. Substitution of $1-\alpha_1-\alpha_2$ in an integral still requires control of the boundary strips for the pointwise minorant.

**The available region.** In [Baker, Harman and Pintz](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf), abbreviated BHP, Lemma 12 on p. 543 uses

$$
 \beta\le\min\left(\frac{3\delta+1-4\alpha^*}{2},
                  \frac{3+\delta-4\alpha^*}{5}\right)-2\epsilon,\qquad
 \alpha^*=\frac{\max(2h(1-\delta)-\alpha,2(h-1)\delta+\alpha)}{2h-1}.
$$

In the definition of $D_0$ on p. 557 the second denominator becomes 2. The accepted Lemma 5.9 retains 5. For $\delta=0.525$, $\alpha=0.476$ we have $h=1$, $\alpha^*=0.476$. Before subtracting $2\epsilon$ the first bound is $0.3355$ and the second is $0.3242$ or $0.8105$, respectively. The test $\beta=0.330$ distinguishes them on an open set for small $\epsilon$. Verification of the total loss requires knowing which region was integrated or how other estimates cover the difference.

**Moving below 0.525.** With $g=5$, [Kumchev, Lemma 2, (2.7)](https://tigerweb.towson.edu/akumchev/a12.pdf#page=4) requires

$$
 \gamma\le\min\{4\delta-2,(36\delta-17)/19,(120\delta-61)/19\}.
$$

At $\delta=0.5249$, $\alpha=0.46$ the geometric limit is $0.1298$ and the middle bound is about $0.09981$. The first bound is $0.0996$, strictly smaller. The two coincide at $0.525$. Also $h(0)$ changes from 11 on the immediate left to 10 at $0.525$, so $\nu(0)$ jumps from a left limit of $0.05$ to $1.05/19$. A continuity argument needs separate control of the changes. The four loss bounds on p. 29 add to $0.30+0.09+0.21+0.34=0.94$. The nominal margin of $0.06$ must survive all changes of regions, boundary estimates and integration errors.

## 3. A hybrid fourth moment

Put $L=\log x$, $T=x^{0.475+\xi}$, $Q=x^c$, $0<2c<\xi<0.01$. Write $\mathcal I$ for summation over primitive nonprincipal characters of moduli $q\le Q$ and integration over $[-T,T]$. Set

$$
 D_\chi(t)=\sum_{m\asymp M} b_m\chi(m)m^{-1/2-it},\qquad
 K_\chi(t)=\sum_{k\in J}(\log k)^j\chi(k)k^{-1/2-it}.
$$

Here $J\subset[K,2K]$ is an interval, $1\le K,M\ll x$, $j=0,1$ and $|b_m|\le\tau(m)^B$. Coefficients are independent of $q,\chi,t$. Fixed powers of $L$ can be absorbed in the estimates. For $K\le4QT$ we claim

$$
 \mathcal I(|D|^2|K|^4)\ll_{\epsilon,B}
 x^{\epsilon+3c}(T+\sqrt T M^2) \qquad(\epsilon>0). \tag{A}
$$

Use [Harman, Watt and Wong, Theorem 2](https://academic.oup.com/qjmath/article-abstract/55/3/307/1577135) in the form quoted by [Natalie Evans, thesis, p. 84, (2.3.23)](https://kclpure.kcl.ac.uk/ws/portalfiles/portal/195254810/2023_Evans_Natalie_21018635_ethesis.pdf#page=85). For $U\ge Q^{3/5}$ the quoted bound is

$$
 \sum_{q\le Q}\frac1{\varphi(q)}\sum_{\chi\bmod q}
 \int_{-U}^{U}|L(1/2+it,\chi)|^4
 \left|\sum_{m\le M} a_m\chi(m)m^{-it}\right|^2dt
 \ll_{\epsilon}(UMQ)^{1+\epsilon}
 (1+M^2(UQ)^{-1/2})\max_m |a_m|^2.
$$

This is an external theorem. The comparison used the displayed statement in the thesis. The proof in the original journal article was unavailable for independent inspection.

Choose $\Phi\in C_c^\infty((1/2,3))$ with values $\mathbf1_J(k)(\log k)^j$ at $k/K$. For nonempty samples use two transitions of width comparable to $1/K$ at half-integers in the unscaled variable and multiply by $(\log(Ks))^j$ at argument $s$. Keep the lower transition inside the support interval even for $K$ near one. The Mellin transform satisfies, for each integer $b\ge1$,

$$
 |\widehat\Phi(iu)|\ll_b L^j (1+|u|)^{-1}(1+|u|/K)^{-b}.
$$

One integration by parts uses $\|\Phi'\|_1\ll L^j$. For $b+1$ integrations the bound on the corresponding derivative norm in logarithmic coordinates is $O_b(L^j K^b)$. Mellin inversion starts on the line of real part one. Shift to real part zero using polynomial growth in fixed vertical strips and the absence of a pole for nonprincipal characters. Thus

$$
 K_\chi(t)=\frac1{2\pi}\int_{\mathbb R}\widehat\Phi(iu)K^{iu}
 L(1/2+i(t+u),\chi)\,du .
$$

Truncate at $V=10QTx^\rho$ for small fixed $\rho>0$. Since $V/K\gg x^\rho$, arbitrary-order decay gives error $O(x^{-100})$. Apply Hölder to the fourth power with the absolute kernel, of mass $O(L^{j+1})$. For fixed $u$, put $v=t+u$. The coefficients of $D$ become $b_mm^{-1/2+iu}$, of squared maximum $x^{o(1)}/M$. Apply the external estimate with length $O(M)$ and $U=2V$, and remove $1/\varphi(q)$ at cost $Q$. Taking a sufficiently small exponent in that estimate yields

$$
 \ll x^{o(1)+\epsilon/3}Q\{UQ+M^2\sqrt{UQ}\}.
$$

Choosing $\rho<\epsilon/3$ gives (A).

**Long factor.** If $K>4QT$, expand the primitive character into additive characters $e(ak/q)$ with $1\le a<q$ and coefficients of size at most $q^{-1/2}$ by the Gauss sum formula. On $J$ the derivative of $av/q-t\log v/(2\pi)$ is monotone and at distance at least $\min(a,q-a)/(2q)$ from every integer. The Kusmin–Landau bound and partial summation give $|K_\chi(t)|\ll\sqrt{Q/K}L^2$. For the remaining product $F$ of length $N\asymp x/K$ with divisor-bounded coefficients, [Kumchev, Lemma 1](https://tigerweb.towson.edu/akumchev/a12.pdf#page=4) gives $\mathcal I(|F|^2)\ll (N+Q^2T)L^{O(1)}$ by summing dyadic moduli and integrating over the origin of a grid of spacing one. Cauchy–Schwarz now gives

$$
 \mathcal I(|FK|)\ll L^{O(1)}Q\sqrt T\sqrt{N+Q^2T}\sqrt{Q/K}
 \ll L^{O(1)}\{\sqrt{x}\sqrt{Q/T}+Q^2\}.
$$

## 4. Four factors at interior points

Let the lengths $M,N_1,N_2,K$ multiply to $\asymp x$ and use the same letters for the polynomials on the critical line. The first three have divisor-bounded coefficients up to fixed logarithmic powers and lengths $x^a,x^{b_1},x^{b_2}$ up to such factors. The last has the unweighted or logarithmic interval form of Section 3. Write $\delta_0=0.525$, $\lambda_0=0.475$, $u=\max(a,\lambda_0)$. Assume

$$
 \begin{aligned}
 a&<\delta_0,& u+b_1+b_2/2&<(1+\delta_0)/2,\\
 u+b_2&<(1+3\delta_0)/4,&
 u+b_1+3b_2/2&<(3+\delta_0)/4.
 \end{aligned} \tag{B}
$$

Then $\mathcal I(|MN_1N_2K|)\ll x^{1/2-\kappa}$ for some $\kappa>0$ if $\xi,c,\epsilon$ are sufficiently small relative to the strict margins. For $K>4QT$ use the long-factor estimate. Otherwise apply Hölder to the second moments of $M,N_1^2N_2,N_2K^2$ with weights $1/2,1/4,1/4$. Use Kumchev's Lemma 1 for the first two moments and (A) with $D=N_2$ for the last. At $\lambda=0.475+\xi$ the exponent is at most

$$
 \tfrac12\max(a,\lambda)+\tfrac14\max(2b_1+b_2,\lambda)
 +\tfrac14\max(\lambda,\lambda/2+2b_2)+O(c+\epsilon)+o(1).
$$

At $\lambda_0$ the four choices in the last two maxima give exactly the four strict inequalities (B).

Another sufficient set of conditions is

$$
 a<\delta_0,\qquad b_2<(1+3\delta_0)/8-u/2,\qquad
 b_1\le\lambda_0/2\ \text{or } N_1\ \text{has the interval form of } K .
 \tag{C}
$$

The last alternative applies only to the restriction on $N_1$. If $K>4QT$, use the long-factor estimate as before. If $N_1$ is an interval sum longer than $4QT$, apply that estimate to $N_1$ with the other factors combined into length $\asymp x/N_1$. For the remaining cases use second moments of $M,N_1^2,N_2^2K^2$ with the same weights. The second contributes exponent $\lambda/4+O(c+\epsilon)+o(1)$ by the ordinary second moment if $b_1\le\lambda_0/2$, or by (A) with $D=1$ for an interval sum. Apply (A) with $D=N_2^2$ for the last term, giving $\tfrac14\max(\lambda,\lambda/2+4b_2)+O(c+\epsilon)+o(1)$. This proves the saving. Compare BHP, Lemmas 3 and 4.

**Grouping.** Suppose $a\le1/2$ and the middle product is made of finitely many factors of nonnegative exponents summing to $\beta$. Each exponent is at most $0.2375$ unless that factor itself has the interval form above. For

$$
 \beta<\min(1.2875-2u,\ 0.705-0.8u) \tag{D}
$$

one can group into $N_1,N_2$ satisfying (B) or (C), as in BHP, Lemma 5. For $\beta\le0.2375$ use $(b_1,b_2)=(\beta,0)$ in (C), allowing an empty product. Otherwise take $b_2\le\beta/2$. The inequalities for $u+b_2$ and $u+b_1+3b_2/2$ follow from (D), leaving $b_2>I=2\beta-1.525+2u$ in (B). We have

$$
 I<\beta-0.2375,\qquad I<\beta/3,\qquad I<H=(2.575-4u)/8 .
$$

The first uses the first bound in (D). For the second use $0.705-0.8u<0.915-1.2u$. For the third substitute the smaller upper bound for $\beta$. The resulting piecewise linear function $I-H$ has maximum zero at $u=233/480$, where the bounds cross. Strictness follows from (D).

If the largest single exponent $d$ is at least $\beta/2$, choose $(b_1,b_2)=(d,\beta-d)$. For $d\le0.2375$ we have $b_2>I$. For $d>0.2375$ the single factor has interval form. Use (B) for $b_2\ge(I+H)/2$ and (C) otherwise. The midpoint keeps a strict margin for both choices. If $d<\beta/2$, a subset has sum in $[\beta/3,2\beta/3]$. Take a single factor of size at least $\beta/3$ if available, otherwise add factors up to the first crossing of $\beta/3$. Choose the smaller side for $b_2$. Then $b_2\ge\beta/3>I$. A fixed positive margin in (D) gives uniform slack in the strict inequalities used, for instance for $\beta\le0.286$.

**Short sums.** For a fixed finite convolution of length $\asymp x$ with coefficients $x^{o(1)}$, Perron truncation at $T$ costs $O(x^{1+o(1)}/T)$ per endpoint $y\asymp x$. Sum $\min(1,Cx/(T|n-y|))$ near $y$, handling equality separately. Even over $O(Q^2)$ primitive characters this is $O(zx^{-\kappa'})$ for $z=x^{0.525}$ and some $\kappa'>0$, since $2c<\xi$. The difference kernel for length at most $z$ is $O(z/\sqrt x)$ by integration on the critical line. The first moment above gives a power saving here too. Its absolute integral permits separate endpoint maxima for each character.

## 5. A large-value estimate for two choices of powers

BHP, p. 556, uses Lemma 18 with $h=1$, $k_1=k_2=0$, $(g_1,g_2,g_3,g_4)=(1,2,3,d)$ and $d=4,5$. Here is a sufficient condition for a hybrid estimate with those powers. Retain $Q^2T$ in the large-value bound, including both powers of the modulus parameter.

Take four Dirichlet polynomials $F_j$ with divisor-bounded coefficients as above and lengths $\asymp x^{\alpha_j}$, $\alpha_j>0$, $\sum_j\alpha_j=1$. Assume $|F_3|\ll_{B,C} x^{\alpha_3/2}L^{-B}$ for all fixed $B,C>0$ when $q\le L^C$, uniformly for the primitive nonprincipal characters and heights considered. Examples from [Kumchev, Lemma 8](https://tigerweb.towson.edu/akumchev/a12.pdf#page=6) use the indicator of integers free of small prime factors with threshold $w\ge\exp(L^{9/10})$. On a dyadic interval $[K,2K)$ take $w=\sqrt{2K}$ to isolate primes for large $K$ of fixed positive exponent. The lemma permits fixed polynomial ranges of shifted heights for nonprincipal characters.

Set $\tau=0.475+\xi+2c$. Require $g_4\alpha_4\ge\tau$. For every nonempty subset $S\subseteq\{1,2,3\}$ assume weights, allowed to depend on $S$, such that

$$
 \sum_{j=1}^4w_j=1,\qquad
 w_j=1/(2g_j)\ (j\notin S),\qquad
 1/(6g_j)\le w_j\le1/(2g_j)\ (j\in S),
$$

$$
 \sum_{j\in S}\alpha_j(1/4+g_jw_j/2)>
 \tau\sum_{j\in S}w_j. \tag{E}
$$

These seven tests correspond to the choices of branches in BHP (5.6)–(5.12) with the stated parameters. We use only the displayed sufficient conditions. If choosing parameters initially at $\tau=0.475$, leave room to increase $\tau$, including in the condition on $\alpha_4$.

For each dyadic conductor block $P/2<q\le P\le Q$,

$$
 \sum_q\sum_{\chi\ {\rm primitive,\ nonprincipal}}
 \int_{-T}^{T}|F_1F_2F_3F_4|\,dt\ll_A P\sqrt x L^{-A}. \tag{F}
$$

Take a grid of spacing one. Sort triples $(t,q,\chi)$ into dyadic classes $Y_j\asymp|F_j|x^{-\alpha_j/2}$. The upper bounds are $L^{O(1)}$ by the divisor estimate. Values below $x^{-10}$ contribute negligibly even using trivial estimates for the other factors. There are $L^{O(1)}$ classes. If a class has $R$ triples, apply both (2.2) and (2.3) of Kumchev's Lemma 1 to $F_j^{g_j}$. The normalized square sum of its coefficients is $L^{O(1)}$ by the fixed divisor bounds and convolution. Hence

$$
 R\ll L^{O(1)}\max\{Y_j^{-2g_j},
 x^\tau\min(x^{-g_j\alpha_j}Y_j^{-2g_j},
            x^{-2g_j\alpha_j}Y_j^{-6g_j})\}.
$$

Let $S$ consist of the indices where the second term is larger. It excludes 4. If nonempty, take the weighted geometric mean of the four bounds and multiply by $\prod_jY_j$. Outside $S$ the powers cancel. For $j\in S$ the exponents of $Y_j$ in the two alternatives are $1-2g_jw_j\ge0$ and $1-6g_jw_j\le0$. The minimum is maximized at their crossing $Y_j=x^{-\alpha_j/4}$. Consequently

$$
 R\prod_jY_j\ll L^{O(1)}x^{\sum_{j\in S}(\tau w_j-\alpha_j(1/4+g_jw_j/2))},
$$

which saves a power by (E).

For $S=\varnothing$ take $w_j=1/(2g_j)$ for $j\ne3$ and $w_3=1/4-1/(2d)$. These weights sum to one and give $R\prod_jY_j\ll L^{O(1)}Y_3^{1-6w_3}$. The residual exponent is $1/4$ for $d=4$ and $1/10$ for $d=5$. Choose $C$ large enough to absorb the logarithmic costs, including all classes, into $PL^{-A}$ for $P>L^C$. For $P\le L^C$ use the extra hypothesis on $F_3$ with sufficiently large $B$. Restore the factor $\sqrt x$ and integrate the origin of the grid over a unit interval to prove (F). Fixed twists of modulus one in the coefficients preserve the bounds provided the extra hypothesis continues to hold.

These are estimates for fixed products. Applying them to coupled prime ranges requires a separation argument. For a translated principal character the lower restriction on the height in Kumchev's Lemma 8 also matters.

## 6. Comparison with more recent work

[Runbo Li, version 8](https://arxiv.org/abs/2308.04458v8), Theorem 2, gives lower constants above $0.209$ and $0.249$ at $\theta=0.524$ and $0.525$ for lengths $x^{\theta+\epsilon}$. Lemma 3.1 uses denominator 5. Section 5 details the calculation at $0.52$. Section 7 gives a lower bound for progressions up to a logarithmic power and a bounded-gap result. The transfer here requires a common minorant with an absolute error summed over a power range of moduli.

The observations below concern the six auxiliary C++ files in that version, read as source code. The line numbers refer to the first file for each exponent. No execution of the numerical integration is claimed.

* In the [0.524 file](https://arxiv.org/src/2308.04458v8/anc/LB_524_160_1.cpp), lines 2048–2050 accept a sum of exponents at most $0.5$, or one exponent at most $0.5$ and the other below $0.286$, in either order. The latter test fits the uniform margin in (D). Lines 2352–2365 cap the first threshold by the first exponent and the last by $0.096=4\delta-2$. The commented integration calls and grid results around lines 2951–2997 do not by themselves certify one-sided errors across all boundaries.
* In the [0.525 file](https://arxiv.org/src/2308.04458v8/anc/LB_525_160_1.cpp), line 2354, and the [0.5248 file without Watt's estimate](https://arxiv.org/src/2308.04458v8/anc/LB_5248_WithoutWatt_160_1.cpp), line 2341, the first test within `belowNu` includes $0.05\le t_1<0.01$, an empty interval. Where the predicate is negated this may enlarge a loss region. The effect on the total depends on the full partition.
* The 0.5248 test in lines 2048–2050 uses $\max(2-2\delta,2t_1)+\max(1-\delta,2t_2)<1+\delta$. It has the shape of Kumchev's Lemma 9 with a small threshold. At $(t_1,t_2)=(0.4,0.27)$ it reads $1.4904<1.5248$, whereas the direct use of Lemma 10 in this order would require $\alpha^*+t_2\le0.7624$ and the left side is $0.76984$. This calculation leaves other groupings and methods available.

[Li's trilinear estimate, version 2](https://arxiv.org/pdf/2610.18923v2#page=2), equation (1), is an integral of ordinary Dirichlet polynomials. A transfer to a power range of moduli would require a hybrid estimate and a new check of the sieve regions. [Ruqing Chen's manuscript](https://zenodo.org/records/25251782) states a lower bound for the prime count at exponent $13/25+\epsilon$.

## 7. Consequences and limitations

Under Theorem 2.3 with its divisor bound, Section 2 of the main paper gives a window of length $X^{0.525}/(\log X)^B$ for each fixed $B\ge0$. Increasing the logarithmic saving absorbs this change since the theorem maximizes over lengths. [Kumchev's theorem](https://tigerweb.towson.edu/akumchev/a12.pdf#page=2) and (4.5)–(4.6) give a separate route at $0.53$.

An independent proof of the full minorant would still need the passage from coupled conditions to the admissible fixed products, the principal-character comparison between short and long intervals, a pointwise construction on the corrected regions and rigorous upper bounds on the total loss. For the exact parameter comparisons run [the local program](../support/set-01/parameters.py) following the [reproduction guide](../REPRODUCE.md). Its scope is the rational arithmetic in the examples.
