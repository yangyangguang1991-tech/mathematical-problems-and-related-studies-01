# Critical probabilities and upper tails for constant-height windows

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-170](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-170) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

For the height $h$ in the [shortest-path paper](manuscript.pdf), put $t=\log N$, $X=\log L$ and
$$
 P(N,L)=N^{-1}\#\{1\le n\le N:h(n)=\cdots=h(n+L-1)\}.
$$
The right endpoint may exceed $N$. We also consider uniform starts in $[1,N-L+1]$.

**Theorem.** There exist absolute constants $\delta>0$ and $C>c>0$ such that for sufficiently large $N$ and $\sqrt t\le X\le\delta t$,

$$
                  e^{-C X^2/t}\le P(N,L)\le e^{-c X^2/t}.                 \tag{1}
$$

For $X/\sqrt t\to\xi\in(0,\infty)$,

$$
 0<\liminf P(N,L)\le\limsup P(N,L)
 \le 2\Phi\left(-\frac{(g-1/a)\xi}{2\sigma}\right)<1.                      \tag{2}
$$

Here $a=\log(3/2)$, $p=2/9$, $\mu=a-p\log2$, $g=(1+p)/\mu$ and $\sigma$ is the one-point standard deviation coefficient in the shortest-path paper. This elementary upper bound uses only marginal laws. Equation (13) of the [multiscale paper](support-01.pdf) gives more information through joint scaling.

## 1. Two arguments inside the window

Section 15 of the shortest-path paper proves, for uniform $n\in[1,N]$ and $u\ge0$,

$$
                  \Pr(|h(n)-gt|>u\sqrt t)\ll e^{-c_1u^2}.                 \tag{3}
$$

Take $j=\lfloor\log_{3/2}(L/2)\rfloor$, $T=(3/2)^j$, $m=\lceil n/T\rceil$. For $U(z)=\lceil3z/2\rceil$,

$$
 n\le Tm\le U^j(m)\le T(m+1)-1<n+2T\le n+L.
$$

The white-predecessor identity gives $h(U^j(m))=j+h(m)$. Each $m\le M=\lceil N/T\rceil$ has probability at most $(T+1)/N\ll1/M$ for $L\le N$. Except at the last value, the preimage count differs from $T$ by at most one, so the total variation distance from uniform is $O(1/T+1/M)$. The two centers differ by

$$
                  gt-j-g\log M=(g-1/a)X+O(1).
$$

This is positive for large $X$. Equality requires the first variable to be at most the midpoint or the second to be at least that midpoint. For $\sqrt t\le X\le t/2$, (3) thus gives $P(N,L)\ll\exp(-c_2 X^2/t)$. At $X/\sqrt t\to\xi>0$, $\log M/t\to1$ and both marginal normal laws give the upper bound of (2) without assuming independence. For $X\ge A\sqrt t$ with $A$ large absorb the implicit constant in the exponential. On $1\le X/\sqrt t\le A$ the upper bound stays uniformly below one by subsequence compactness. This proves the upper half of (1) for $\delta<1/2$.

## 2. Uniform estimates after compression

Read ternary digits of the start independently and uniformly from right to left for all $L$ paths. In the two-state recursion let $S=3D-P$, where $D$ counts extra steps and $P$ is the pair flag. From a singleton the increment is two with probability $1/3$ and zero otherwise. From a pair it is one with probability $2/3$ and zero otherwise. Thus $S_r-S_0-2r/3$ is a martingale with jumps bounded by two. Every score difference $Z$ is a martingale with jumps of size at most two. At gap one the higher path is a singleton and the lower a pair. The gap cannot change sign without visiting zero.

After any $K=2\lceil X/\log(9/8)\rceil$ digits, equal counts imply upper endpoint differences below 30 at all later times. Merge identical states with the same count and affine endpoint. There are at most 30 representatives at each score, since the score determines the count and state. The score width $W_0$ at time $K$ is at most $3K=O(X)$. The following estimates hold conditionally on every such history.

The pair estimate in Section 4 of the shortest-path paper gives the merger time bound

$$
                      \Pr(\tau>m)\ll (1+|Z_0|)/\sqrt m.                  \tag{4}
$$

For initial scores in an interval of length $D_0$, the expected remaining number after $m$ steps is at most $1+C_3(1+D_0)/\sqrt m$. Sort by score and sum (4) over consecutive representatives, whose initial gaps sum to at most $D_0$.

Starting at zero, the probability of reaching $|Z|\ge h$ before merger is $O(1/h)$. Use the 13-round trial, with success probability at least $3^{-13}$. For $h>26$, failure leaves a gap of at most 26 and the chance of reaching $h$ before zero is at most $26/h$ by the stopped martingale on that side. Sum over the bounded expected number of trials. Smaller $h$ require only a larger constant. For a path starting $s\ge0$ above a reference path, the probability of falling at least $h$ below it within $m$ rounds is therefore

$$
                       \ll h^{-1}\exp(-s^2/(8m)).                         \tag{5}
$$

Apply the maximal Azuma inequality to the first visit to zero and the preceding bound from that visit. The reverse direction has the same estimate.

Finally start at $\ell<z<u$ with integral endpoints $\ell\ge0$ and $u$. Stop at the first $Z\le\ell$ or $Z\ge u$. The time $\tau_0$ satisfies

$$
 \mathbb E\tau_0\ll(z-\ell+1)\sum_{\ell<s<u}(1+v_3(s)).                    \tag{6}
$$

For each interior integer $s$, the stopped potential $\min(Z,s)-\ell+1$ is a nonnegative supermartingale, allowing for one unit of overshoot. At $Z=s$ its expected decrease is half the conditional expected absolute increment, at least half the departure probability. Truncate first at a bounded time. The expected number of departures is at most $2(z-\ell+1)$. The conditional waiting time on each visit is $O(1+v_3(s))$ by Section 4 of the shortest-path paper. Every visit thus ends almost surely. Summing its mean duration over visits and then $s$ proves (6).

## 3. Contracting the width

For sufficiently large integers $k$ assume

$$
 W>20k,\qquad \sum_{W-10k\le s\le W+10k}(1+v_3(s))\le100k,                 \tag{7}
$$

where $W$ is the current width. We show that with conditional probability at least $1/8$ a stopping time within $C_4k^2$ rounds has width at most $W-2k$. The constants are uniform in the history and group count.

**Initial period.** Choose reference paths of lowest and highest scores $l,h$. Run $m=\lfloor\epsilon k^2\rfloor$ rounds. The chance that either reference deviates by more than $k/2$ from its initial score plus $2m/3$ is $O(\exp(-c_5/\epsilon))$. By (5), the probability of a path passing either reference outwards by $k/2$ is

$$
              \ll k^{-1}\sum_{s\ge0}\exp(-s^2/(8m))\ll k^{-1}+\sqrt\epsilon
$$

since each score has at most 30 representatives. Choose $\epsilon>0$ small and then $k$ large. With probability at least $3/4$ the new extreme scores $l',h'$ are within $k$ of $l+2m/3,h+2m/3$. Call this event $G$. The new width $W'$ differs from $W$ by at most $2k$.

**Tracking the new extremes.** On $G$ select paths realizing $l',h'$ and keep them fixed. Stop their difference at exit from $(W'-6k,W'+6k)$. By (6) and (7) the conditional expected time is $O(k^2)$. The stopped martingale is bounded and the overshoot is at most one, so the lower exit probability is at least $6k/(12k+1)$. For a sufficiently large absolute $A$ the probability of a lower exit within $M=\lceil Ak^2\rceil$ further rounds is at least $1/3$.

**Intermediate paths.** We bound the joint probability of $G$ and an outward crossing of the new lower reference by $k$ in the next $M$ rounds. Paths initially in $[l,l+k^{3/2}]$ leave at most $1+O_\epsilon(k^{1/2})$ representatives in expectation by (4). Condition on the new history and use (5) at cost $O(1/k)$ for each. Their total contribution is $O_\epsilon(k^{-1/2})$.

For an initial score $l+s$ with $s>k^{3/2}$, a final gap smaller than $s/2$ on $G$ requires deviation of at least $s/2-k\ge s/3$ in the initial period. Otherwise the new gap is at least $s/2$, so a subsequent meeting requires a corresponding martingale deviation within $M$ steps. Summing both estimates gives $O(\sum_{s>k^{3/2}}e^{-c_6 s^2/k^2})=o(1)$. The upper extreme is handled identically.

The joint success probability is at least $(3/4)(1/3)-o(1)\ge1/8$. At the lower exit the true width is at most $W'-6k+2k\le W-2k$. In defining success we need only inspect crossings through the stopping time. The longer horizon above is used to bound failure.

## 4. Choosing the step size

Take a sufficiently large base integer $k_0$. At $W>100k_0$ choose the least $k\ge k_0$ satisfying the sum condition of (7). For $W>20s$ the sum of valuations in $[W-10s,W+10s]$ is at most $10s$ plus the largest valuation there, by counting multiples of $3^j$. Thus $s=k_0+\lceil\log_3(2W)\rceil$ works and $W>20s$ for sufficiently large $k_0$. The selected $k$ satisfies both conditions.

If $k>k_0$, failure at $s=k-1$ forces a valuation greater than $100s-(20s+1)-10s=70s-1$. Some integer within $10k$ of $W$ is divisible by $3^k$. Along successive successes the widths strictly decrease. Hence each such $k$ is selected at most $(20k+1)\lfloor2W_0/3^k\rfloor$ times. These steps contribute $O(W_0)$ to $\sum k^2$. The steps with $k=k_0$ contribute $O(k_0 W_0)$ since each reduces the width by at least $2k_0$. There are at most $W_0/(2k_0)$ steps in total and their duration is $O(k_0W_0)$.

When $W\le100k_0$, after $\lceil C_7 k_0^2\rceil$ rounds the expected number of remaining representatives is at most $3/2$ by (4) for sufficiently large $C_7$. The probability of full merger is therefore at least one half. Success throughout has probability at least $\tfrac12(1/8)^{\lceil W_0/(2k_0)\rceil}$ within $C_8(k_0W_0+k_0^2)$ rounds. Multiply the conditional estimates at the successive stopping times, counting any unused steps as automatic successes.

## 5. Returning to integers

Take $k_0=\lfloor c_9t/X\rfloor$ in the range of (1). First choose $c_9>0$ small and then $\delta$ small. This ensures the required lower threshold for $k_0$ and

$$
 K+C_8(k_0W_0+k_0^2)+1\le m_*=\lfloor t/(2\log3)\rfloor,
$$

since the left side is $O((\delta+c_9+c_9^2)t)+1$. Also $1+W_0/k_0=O(X^2/t)$. Fill any unused digits up to $m_*$. Complete merger persists, so its probability is at least $\exp(-C_{10}X^2/t)$.

Put $B=3^{m_*}\le\sqrt N$. Each successful residue class has at least $\lfloor N/B\rfloor-1$ starts up to $N$ with positive free tail. The reverse recursion is valid throughout and all heights agree. Thus the integer probability is at least half the digit probability. The same count on $[1,N-L+1]$ works since $L\le N^\delta=o(N)$. For the upper bound the change of denominator costs a factor $1+o(1)$, absorbed by decreasing $c$ in (1).

For $0<\xi\le1$ increase the length if necessary to $\lceil\exp(\sqrt t)\rceil$. Monotonicity of the number of successful starts, with asymptotically equivalent denominators, gives the positive lower bound in (2). Neither the exact critical curve nor the optimal exponential constants are determined by this argument.
