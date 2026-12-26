# Coalescing Brownian limits and short intervals

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-170](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-170) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This supplement proves the local limit used in the [multiscale paper](support-01.pdf). The two-state recursion, the error bound of 14 and the waiting-time estimates are in Sections 2–5 of the [shortest-path paper](manuscript.pdf). The input here consists of uniform ternary digits. Passing to heights on an ordinary finite interval requires a separate argument.

## 1. Statements

Fix a finite set of labels. As $b\to\infty$ let the initial state of label $i$ be $P_{i,0}\in\{0,1\}$ and its upper endpoint be

$$
 A_{i,0}=2^{L+d_i}X+e_i,\qquad 0\le L\le0.005b.
$$

Here $L,d_i$ are nonnegative integers and $e_i$ are integers. Assume

$$
 d_i/\sqrt b\longrightarrow a_i,\qquad
 \log(2+|e_j-2^{d_j-d_i}e_i|)=o(b)\quad(d_j\ge d_i).
$$

In particular, the offsets can be $2^{L+d_i}\theta+O(1)$ for common $\theta\in[0,1]$. In an experiment of length $n$, uniformity of $X\bmod 3^n$ suffices. All paths use the same representative. Use the table formally even at zero, negative arguments or the root.

Let $D_{i,r}$ be the extra cost accumulated in $r$ rounds, $E_{i,r}=d_i+D_{i,r}$, $p=2/9$, $v=2/27$. Given the first $r$ ternary digits, the slope of the endpoint in the remaining tail is $2^{L+r+E_{i,r}}$. Labels have merged when their effective exponents $E$, states $P$ and affine endpoints agree. Write $\tau_{ij}$ for the first such time. Interpolate linearly between the values

$$
             V_i^{(b)}(r/b)=(E_{i,r}-pr)/\sqrt b.
$$

**Theorem 1.** On compact time intervals these paths converge jointly in law to coalescing Brownian motions started at the $a_i$, with variance rate $v$. Their scaled merger times $\tau_{ij}/b$ converge jointly to the corresponding first meeting times, with truncation at the observation horizon if required. Merger indicators at finitely many fixed positive times may be included. In particular for $s>0$,

$$
 \lim_b\Pr(\tau_{ij}>\lfloor bs\rfloor)
 =2\Phi\left(\frac{|a_i-a_j|}{\sqrt{2vs}}\right)-1.                 \tag{1}
$$

Equal limiting starting points meet at time zero. One construction uses independent Brownian drivers in label order. Each path follows its driver until hitting an earlier path and then follows that path.

**Theorem 2.** On $[0,1]$ set $\mu=\log(3/2)-p\log2$ and $U=\lfloor2^{-L}\exp(\mu b-b^{3/4})\rfloor$. Independently of $X$, choose independent uniform integers $u,u'$ in $[0,U)$. Drive two families by $X+u,X+u'$ respectively, allowing different admissible initial data with the same $L$. The two systems, each with its own internal merger times, have independent limits as in Theorem 1. For identical initial data let $\mathcal V_b$ denote the observed paths and merger data and $\mathcal V$ the limit. For bounded continuous $f$, or bounded $f$ whose discontinuity set has limit measure zero,

$$
 \mathbb E_X\left|\mathbb E_u[f(\mathcal V_b(X+u))\mid X]
               -\mathbb E f(\mathcal V)\right|^2\longrightarrow0.      \tag{2}
$$

## 2. A counting estimate

Order two labels so $d_B\ge d_A$. Put $d=d_B-d_A$, $e=e_B-2^d e_A$. Thus $B_0=2^d A_0+e$. Both endpoints are uniform modulo any available power of three. For $a=D_{A,r}$, $l=D_{B,r}$, $D=d+l-a$, put $c_l=(2/3)^r2^l$ and define $c_a$ similarly. When $D\ge0$,

$$
 e_r=B_r-2^D A_r\in\mathbb Z,\qquad |e_r-c_l e|\le14(1+2^D).            \tag{3}
$$

The two slopes cancel, so $e_r$ depends only on the first $r$ digits. The bound uses $2^Dc_a=2^d c_l$.

For every integer $y$,

$$
 \Pr(D_{B,r}=l,\ B_r\equiv y\bmod 2^{r+l})\le30\cdot2^{-r-l}.           \tag{4}
$$

Indeed, each qualifying class of $B_0$ modulo $3^r$ has exactly one integer representative $x$ with endpoint $y$, since adding $3^rz$ adds $2^{r+l}z$ to that endpoint. There are at most $1+28/c_l$ possibilities by $|c_lx-y|\le14$. Divide by $3^r$ and use $c_l\le4/3$. The representative chosen for this one-coordinate count need not occur in the original pair.

Suppose $r\ge d$. Fix both costs and both current states. Then $D\le r+l$. For $D\ge0$, $e_r\equiv B_r\bmod 2^D$, so (4) gives joint mass at most $30\cdot2^{-D}$ for each prescribed residue of $e_r$ modulo $2^D$ together with the fixed data. If $2^D\ge3^k$, the interval in (3) contains $O(2^D/3^k)$ integers in each class modulo $3^k$. Therefore

$$
 \Pr(\text{specified data},\ e_r\equiv\xi\bmod3^k)\ll3^{-k}.            \tag{5}
$$

Conditionally on the first $r$ digits, $A_r\bmod3^k$ is uniform because its tail slope is a power of two. Hence the fixed data together with *both* prescribed residues modulo $3^k$ have mass $O(3^{-2k})$. This is a joint bound. Conditioning on the specified costs and states could divide it by a very small probability.

## 3. Cross-variation before approach

Let $\mathcal F_r$ record initial data and the first $r$ digits. Set

$$
 Y_{i,r}=D_{i,r}-D_{i,r-1}-(P_{i,r}-P_{i,r-1})/3-p,\qquad
 \Gamma_r=\mathbb E(Y_{A,r}Y_{B,r}\mid\mathcal F_{r-1}).
$$

The $Y$ are martingale differences of absolute value at most one. The increment before centering is $2/3$ with probability $1/3$ from a singleton or $1/3$ with probability $2/3$ from a pair, and zero otherwise. The conditional variances are $8/81$ and $2/81$. On each path the successive new states are independent Bernoulli variables of parameter $1/3$ by the table. The mean variance is $v$.

Put $Z_r=3(E_{B,r}-E_{A,r})-P_{B,r}+P_{A,r}$, interchanging labels if necessary when $d=0$ to have $Z_0\ge0$. Take $k=\lceil b^{1/3}\rceil$, $M=\lceil k\log_2 3\rceil$, $R=\inf\{r:Z_r\le3M\}$. For fixed $H>0$,

$$
 \frac1b\max_{n\le Hb}\left|\sum_{r=1}^{n\wedge R}\Gamma_r\right|
 =O_{\Pr}\left((d+k)/b+\sqrt{\log b/k}\right).                        \tag{6}
$$

First use actual products. Skip $d$ rounds and divide the remainder into blocks of $k$ rounds. In a comparison experiment the two initial residues of a block are independent and uniform modulo $3^k$, with the two states fixed. The products of the differences are bounded martingale differences. The proportion of residue pairs for which the absolute sum exceeds $k\epsilon$ is at most $2\exp(-k\epsilon^2/2)$.

At a real block start $r<R$ we have $D\ge M$. For each of the $O_H(b^2)$ choices of costs and states, bound the probability of a bad pair by (5) and the joint residue estimate following it. Retain only $D\ge M$ in discarding the stopping condition. Summing over block starts and taking $\epsilon=4\sqrt{\log b/k}$ gives failure probability $O_H(b^{-5})$. The initial segment and the final partial block cost at most $(d+k)/b$. This proves (6) for products. The difference from the predictable sum, divided by $b$, has maximum $O_{\Pr}(b^{-1/2})$ by the martingale maximal inequality. On each coordinate the same inequality for centered functions of the new states gives

$$
 \max_{n\le Hb}\left|\sum_{r=1}^n
  (\mathbb E(Y_{i,r}^2\mid\mathcal F_{r-1})-v)\right|=O_{\Pr}(\sqrt b). \tag{7}
$$

## 4. From approach to merger

The martingale $Z$ has jumps of size at most two. It cannot change sign before hitting zero. The conditional tail for the additional time to hit zero starting at $z$ is

$$
                    \Pr(\text{wait}>h\mid\mathcal F)
                    \ll\min(1,|z|/\sqrt h),\qquad h\ge1.                 \tag{8}
$$

Indeed the holding-time proof in Sections 4 and 5 of the shortest-path paper only uses the slope ratio at nonzero $Z$. The expected holding time at $s>0$ is $O(1+v_3(s/3))$ when $3\mid s$ and $O(1)$ otherwise. Applying $\min(Z,s)$ up to zero or the level $K$ gives expected time $O(|z|K)$ and upper exit probability at most $|z|/K$. Interchange labels for negative starts and take $K$ of order $\sqrt h$. In particular $R$ is finite almost surely when the experiment is continued indefinitely.

Choose $r_*=o(b)$ such that $(2/3)^r2^{\lceil r/2\rceil}|e|\le1$ for all $r\ge r_*$. This uses the offset hypothesis. At equal effective exponents the endpoint difference is then at most 29 by (3). The 13-round trial and retry bound in the shortest-path paper apply. The conditional tail for actual merger after any such time is $O(\min(1,(1+|Z|)/\sqrt h))$. With $R'=R\vee r_*$, bounded increments give $\mathbb E|Z_{R'}|\le3M+2\sqrt{r_*}$. It follows that

$$
                         0\le\tau_{AB}-R=o_{\Pr}(b).                     \tag{9}
$$

One may append independent digits and truncate at the observation horizon. After merger the increments agree. Equations (6), (7) and (9) thus imply

$$
 \sup_{0\le t\le H}\left|b^{-1}\sum_{r\le bt}\Gamma_r
          -v(t-\tau_{AB}/b)_+\right|\longrightarrow0
                \quad\text{in probability}.                             \tag{10}
$$

## 5. The functional limit and the first encounter

We use the bounded-increment case of the [martingale functional central limit theorem, Whitt, Theorem 2.1](https://arxiv.org/pdf/0712.1929#page=3). For clarity, if the cumulative predictable covariance of fixed-dimensional bounded martingale differences $\xi_r$, divided by $b$, converges uniformly in probability on compact intervals to $tvI$, then the linearly interpolated sums divided by $\sqrt b$ converge to independent Brownian motions of variance rate $v$.

Here is a proof in this setting. For a bounded deterministic step function $u$ set $W_r=u(r/b)\cdot\xi_r/\sqrt b$ and $\psi_r=\mathbb E(e^{\mathrm iW_r}\mid\mathcal F_{r-1})$. Taylor expansion gives
$$
 \psi_r=1-\tfrac12\mathbb E(W_r^2\mid\mathcal F_{r-1})+O(b^{-3/2}).
$$
Up to $\lfloor bH\rfloor$, the product converges in probability to $\exp(-v\int_0^H|u|^2/2)$, and all partial products have modulus bounded away from zero. The quotient of $\exp(\mathrm i\sum W_r)$ by the corresponding product is a bounded complex martingale of mean one. Replacing the product by its limit in the expectation gives finite-dimensional convergence. For each coordinate the exponential martingale inequality on a block of at most $2\delta b+2$ steps bounds the probability of normalized oscillation above $\epsilon$ by $2\exp(-c\epsilon^2/\delta)$ for fixed $\delta>0$ and large $b$, after adjustment of $c$. Cover by $O_H(1/\delta)$ overlapping blocks and let $\delta$ decrease to zero to get tightness.

The corrected coordinates $(E_{i,r}-pr-P_{i,r}/3)/\sqrt b$ have increments $Y_{i,r}/\sqrt b$ and are within $1/(3\sqrt b)$ of the original paths. Retain all of A's increments. After $R$, replace B's increments before normalization by independent fair signs times $\sqrt v$. The choice of which increment to use is predictable. Equations (6) and (7) give the independent Brownian limit for these two drivers.

In this modified system $R/b$ is the first grid time at which the corrected difference is at most $M/\sqrt b$. Its limit path has law $|a_B-a_A|+\sqrt{2v}\,W(t)$ for standard Brownian motion $W$. It stays strictly positive on compact intervals before its first zero and takes a negative value arbitrarily soon after that zero almost surely, by the strong Markov property and reflection. This includes a zero start. These properties ensure continuity of the first-passage limit even with the varying mesh and threshold. The reflection principle gives (1).

At $R$ the corrected gap is $O(M/\sqrt b)$. By tightness and (9), the difference stays negligible between $R$ and true merger on each fixed compact time interval. Thereafter the paths agree. Thus the limiting pair follows the two drivers until the first meeting and then follows A. First meeting times have no atoms at positive times, so inclusion of the merger indicators follows by extending slightly beyond the observation horizon.

## 6. Finitely many labels

Immediately before each round keep the smallest label in each merged class as representative. Define auxiliary drivers by using $Y_{i,r}$ while $i$ represents a class and fresh independent fair signs times $\sqrt v$ otherwise. A label losing representative status never regains it. Its variance discrepancy is controlled by the maximum in (7) up to that loss. For any pair the simultaneous period of representation is an initial segment ending no later than their merger. Equation (10) controls their cross-variation on that segment. Thus all auxiliary drivers have independent Brownian limits $U_i$ with the required initial positions.

Take a joint subsequential limit of paths, drivers and merger times. Tightness follows from the coordinate and pair results. Almost surely each pair of limiting paths meets first at the limiting merger time and agrees thereafter. For path $i$ let $\sigma_i$ be the minimum of these times over smaller labels, with minimum of the empty set equal to infinity. Before $\sigma_i$ the path equals $U_i$ by the discrete identity with its driver. One can check this first at rational times strictly before $\sigma_i$ and then use continuity, including at $\sigma_i$. For $\sigma_i=0$ the initial positions already agree.

Consequently $\sigma_i$ is exactly the first time $U_i$ meets an earlier constructed path, which it follows from then on. Several earlier paths meeting it simultaneously agree thereafter. This recursion identifies every subsequential limit and proves Theorem 1. The original discrete paths need no independence assumption before meeting.

## 7. Two local samples

Include $u,u'$ in the initial history, then reveal the low ternary digits of $X$. Within each group all martingale and merger estimates remain valid. For a pair from different groups we show that the cumulative cross-variation divided by $b$ tends uniformly to zero in probability. Use blocks of length $k=\lceil b^{1/3}\rceil$, discarding the final $\lceil b^{4/5}\rceil$ rounds and one incomplete block. To estimate the mass of bad blocks only, fix the full value of $X$. The two groups now use independent shifts.

For a block starting at $0\le r\le b/10$ we have
$$
 \log U\ge(\mu-0.005\log2)b-b^{3/4}-O(1)\ge(r+k)\log3
$$
eventually. The starting slope in the shift is a power of two, so each initial residue modulo $3^{r+k}$ has mass at most $2\cdot3^{-r-k}$. For each prefix of length $r$ the remaining slope is still a unit. Thus a specified state and endpoint residue modulo $3^k$ at the block start have joint mass at most $2\cdot3^{-k}$.

For $r>b/10$, first exclude $|D_{i,r}-pr|>b^{2/3}$ at cost $O(\exp(-c b^{1/3}))$ in the full experiment by bounded martingale differences. For any remaining count $l$, put $\alpha_i=2^{L+d_i}c_l$. Uniformly over these blocks,

$$
 \begin{aligned}
 \log\alpha_i&\le-\mu b/10+0.005b\log2+(\log2)b^{2/3}+O(\sqrt b)<0,\\
 \log(\alpha_i U)&\ge\mu b^{4/5}-b^{3/4}-(\log2)b^{2/3}-O(1)\ge k\log3 .
 \end{aligned}
$$

The endpoint is within 14 of $\alpha_i(X+u)+c_l e_i$. With $X$ fixed, the mass of a specified residue, count and state is therefore at most
$$
 U^{-1}\left((\alpha_i U+28)/3^k+1\right)(1+28/\alpha_i)\ll3^{-k}.
$$
Indeed the first factor in parentheses counts possible endpoint values, and the second counts shifts per value. We have imposed the count as part of the event, without conditioning on it.

Multiply the two shift bounds at fixed $X$. Applying the comparison experiment of Section 3 and summing over costs, states and block starts bounds the total failure probability by
$$
 O(b)\exp(-cb^{1/3})+O(b^3)\exp(-k\epsilon^2/2).
$$
Take $\epsilon=4\sqrt{\log b/k}$. The omitted part costs $O(b^{-1/5})$ after normalization. Thus all partial sums of actual cross-products divided by $b$ are negligible. The martingale maximal inequality gives the same for predictable cross-products in the original, digit-by-digit filtration.

Use representatives and independent auxiliary signs separately in the two groups. The simultaneous period of representation of any two labels is still an initial segment. Section 5 gives independent limiting drivers across both groups and Section 6 reconstructs each group from its own drivers. This proves independence in the limit. Given $X$, experiments with the same parameters are conditionally independent and identically distributed. The conditional second moment identity and convergence of the two-sample product, using a conjugate for complex $f$, give (2).

## 8. Uniformity for rectangles

Let $X$ be uniform on an initial integer interval of length divisible by $3^b$ and let $V$ be an independent uniform real in $[0,1)$. For example one may set $e_i=\lfloor2^{L+d_i}V\rfloor$. More generally the offsets may depend on $V$ under the same uniform offset condition. Let $Q_b=((d_i+D_{i,b}-pb)/\sqrt b)_i$ and $Q$ be the limiting endpoints. Write $C_b,C$ for the events of a given merger partition at time one or for the full spaces. For axis-parallel rectangles,

$$
 \mathbb E_{X,V}\sup_I
 \left|\Pr_u(Q_b\in I,C_b\mid X,V)-\Pr(Q\in I,C)\right|\to0.             \tag{11}
$$

For each fixed rectangle its boundary has measure zero by the continuous Gaussian marginals, including when there is positive mass on a diagonal. Apply (2). Convergence is uniform over deterministic offsets satisfying a fixed envelope $\log(2+|e_j-2^{d_j-d_i}e_i|)\le\rho_b=o(b)$ for $d_j\ge d_i$, by choosing a violating sequence if uniformity failed. We may therefore integrate over $V$. Choose finitely many marginal quantiles with each intervening strip, including the tails, of mass at most $\epsilon$. Approximate any rectangle from inside and outside on the resulting grid. The limiting discrepancy is at most $2m\epsilon$ for $m$ labels, also after intersection with $C$. The expected maximum error on the finite grid tends to zero by summation. Let $\epsilon$ decrease to zero. Incomplete final blocks of negligible relative size can be discarded.

The endpoint partition can equally use exact equality of effective counts. True merger implies that equality. The event of equal counts without merger has vanishing probability by joint convergence with the indicators and the closed-set bound on the diagonal. Summation over a fixed number of pairs gives the conditional version in mean. Equation (11) controls a single rectangle chosen even after observing $X,V$. Summing over a growing number of rectangles would require additional estimates.

## 9. Scope

The counting and first-approach arguments allow arbitrary fixed offsets. The subexponential difference hypothesis enters at (9) for actual merger. Shared random starting points can lead to a mixture of independent conditional limits. Unconditional independence in Theorem 2 uses deterministic limiting starts. No conclusion here extends the prefix experiment beyond the available uniform digits.
