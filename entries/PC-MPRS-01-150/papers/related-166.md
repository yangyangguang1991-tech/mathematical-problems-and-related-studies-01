# Growing families and sparse sets of translates

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-150](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-150) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We use the signed hypotheses, notation and pair estimates of the local paper on counted coalescence. Thus the fixed system has coprime $\ell\ge3,m\ge2$, negative drift $m^{\ell-1}<\ell^\ell$, admissible signed remainders and the finite absorption condition of [Petojević and Tamura](https://arxiv.org/pdf/2611.39424v1#page=113). The spacing $d$ is their obstruction index. For the binary shortcut map the sharp full-block bound and a conditional approximation using the count range appear in [functor_vector](https://rstation.ai/problems/collatz/papers/374). This supplement treats translated families with the stated general signed hypotheses.

## 1. Results

Take $D\ge2$, $I\subset\{0,\ldots,D-1\}$, $|I|\ge2$ and $L=\log D$. Start all paths at $X+di$ for $i\in I$, using the same Haar input $X$. Let $T_I$ denote the first common endpoint with a common count, and write

$$
 R_n=\max_{i\in I} K_n(i)-\min_{i\in I} K_n(i),\qquad
 \Lambda_I=\lim_n\mathbb E R_n,\qquad
 G(x)=2\Phi(x/\sigma)-1,\quad \sigma^2=2(\ell-1)/\ell^2.
$$

There is a sufficiently large system-dependent $C$ such that the limit exists, $2/\ell\le\Lambda_I\ll L$, and
$$
 0\le\Lambda_I-\mathbb E R_n\ll\Lambda_I/\sqrt n,\qquad n\ge CL.            \tag{1}
$$

With $\gamma_0=G'(0)=\ell/\sqrt{\pi(\ell-1)}$, we have

$$
 \Pr(T_I>t)\sim\gamma_0\Lambda_I/\sqrt t
 \quad\text{if }L(1+\log |I|)=o(t),\quad t\to\infty.                      \tag{2}
$$

This includes $L=o(\sqrt t)$ and permits larger diameters for sparse families. Put $n_D=\lceil CL\rceil$. If $D\to\infty$ and $t/L\to\infty$, then

$$
                    \Pr(T_I>t)\sim\mathbb E G(R_{n_D}/\sqrt t).            \tag{3}
$$

If $|I|\ge D^\delta$ for fixed $\delta>0$, then $\Lambda_I\asymp_\delta L$ and (3) holds for any positive integer deadlines as $D\to\infty$. The expectation is a finite average over $\ell^{n_D}$ residues. It need not be replaced by a deterministic range. For a full window the paper proves at all $D\ge2,t\ge0$ that

$$
                   \Pr(T_I>t)\asymp\min(1,L/\sqrt{t+1}).                   \tag{4}
$$

## 2. Pair estimates

After a fixed prefix the selected lower-count endpoint has uniform Haar law because its free-tail coefficient is a power of $m$. If the upper endpoint is $m^s$ times the lower plus $B$, put $z=B/m^s$. At every return to level zero $d\mid B$, by subtracting the two congruences of Section 2 of the paper at equal counts. At a positive gap that divisibility need not hold. At all reachable states, with $A$ the remaining merger time, (P3), (P5) and (11) give

$$
 \mathbb E N_\infty\ll1+|z|^q,\qquad
 \mathbb E|z(u)|^q\le\phi^u|z|^q+O(1),\qquad
 \Pr(A>v)\ll(s+1+|z|^q)/\sqrt v,                                          \tag{5}
$$

where $\phi=\phi(q)<1$ and $N_\infty$ counts visits to zero before absorption. For the first return to zero from a positive gap we also have the relative estimate below.

Let $\tau_0$ be the first time the count gap reaches zero from a positive gap $s$ and any integer relation offset $D$. For the first hit we need no admissibility restriction on $D$. Uniformly in $s\ge1$ and $D\in\mathbb Z$,
$$
                 \Pr_{s,D}(\tau_0>v)=(1+o(1))G(s/\sqrt v).                \tag{6}
$$
For scaled gaps tending to a positive finite limit this is Section 7 of the main proof. For scaled gaps tending to infinity the maximal martingale inequality gives probability tending to one. Suppose $s/\sqrt v\to0$. Stop first at zero or $h=\lceil\epsilon\sqrt v\rceil$. The chance of hitting $h$ is $s/h$ and the expected time is $O(sh)$. Requiring a further $v$ steps without a hit of zero gives the lower bound $(s/h)(G(\epsilon)+o(1))$. For the upper bound discard an initial duration above $\eta v$ and require survival from $h$ for $(1-\eta)v$ steps. This gives
$$
 \frac{s}{h}\left(G(\epsilon/\sqrt{1-\eta})+o(1)\right)
                             +O(sh/(\eta v)).
$$
After division by $s/\sqrt v$, let $v\to\infty$, then $\eta=\sqrt\epsilon$ and $\epsilon\downarrow0$. Both bounds tend to $\gamma_0$. These alternatives exhaust subsequences and prove uniformity.

## 3. Ordering the representatives

Retain one label per distinct endpoint and count at each time $n$. Put
$$
 Z_i(n)=F^n(X+di)-m^{K_n(i)}X/\ell^n,\qquad
 U_n=\sum_{\text{retained}}|Z_i(n)|^q,\qquad B_n=\#\{\text{retained labels}\}.
$$

The intercepts are functions of the prefix alone. The separation and drift argument in Section 12 of the paper only uses $|I|\le D$ and $U_0\le d^qD^{1+q}$. Thus $\mathbb E(B_k+U_k)\ll L$ at $k=\lceil C_1L\rceil$. Define
$$
 W_n=\mathbf1_{\{B_n>1\}}(B_n+U_n),\quad w_n=\mathbb E W_n,\quad
 b_n=\mathbb E(B_n-1),\quad v_n=\mathbb E[\mathbf1_{\{B_n>1\}}U_n].
$$
The number of representatives cannot increase, so $w_n\le2b_n+v_n$ and $v_{n+1}\le\phi v_n+2(R/\ell)^q b_n$.

Condition on the time-$n$ history, sort representatives by decreasing count and track the chosen original labels in this fixed order. Let $s_i(u)$ be the signed count difference between the $i$th and next labels after $u$ more steps, so $s_i(0)\ge0$. The normalized offset at the start is the higher-count intercept divided by $m^{s_i(0)}$ minus the lower-count intercept. Its $q$th absolute power is bounded by the sum of their $q$th absolute powers. By (5) the sum of the conditional expected numbers of future visits to zero before each adjacent merger is $O(W_n)$. The signed differences are martingales and the drift of each absolute difference is supported on its zero set. Consequently

$$
 \mathbb E\left[\sum_i(|s_i(u)|-s_i(u))\mid\mathcal F_n\right]\ll W_n,
 \qquad
 \mathbb E\left[\sum_i(1+|z_i(u)|^q)\mid\mathcal F_n\right]\ll W_n .        \tag{7}
$$

The range is a submartingale by convexity after subtracting common drift. It is at most the total variation along the fixed order. Since the signed sum initially equals $R_n$,

$$
                    0\le\mathbb E R_{n+u}-\mathbb E R_n\ll w_n .
$$
At $n=k$ this proves existence and the upper bound for $\Lambda_I$. For any pair with nonzero difference $c$, their first $\nu_\ell(c)$ residues coincide. The next step yields a gap one with probability $2/\ell$, proving the lower bound by submartingality.

The number of remaining representatives is at most one plus the number of adjacent pairs still unmerged in the fixed ordering. Summing (5) gives
$$
                     b_{n+u}\ll(\Lambda_I+w_n)/\sqrt u,\qquad u\ge1.         \tag{8}
$$
In iterating the inequality for $v$ from $j$ to $3j$, use $b_n\le w_j$ for $j\le n<2j$ and (8) for the last $j$ steps. Thus
$$
                 w_{3j}\ll\phi^j w_j+(\Lambda_I+w_j)/\sqrt j .
$$
Starting from $w_k\ll L$ gives $w_{3k}\ll\sqrt L$ and $w_{9k}\ll\Lambda_I$, using the uniform positive lower bound on $\Lambda_I$. For $n\ge36k$, (8) from $9k$ now bounds $b_u\ll\Lambda_I/\sqrt u$ for $u\ge\lfloor n/2\rfloor$. Monotonicity of $b$ and geometric contraction from $9k$ give $v_{\lfloor n/2\rfloor}\ll\Lambda_I$. Iterating from there gives
$$
                            w_n\ll\Lambda_I/\sqrt n .                       \tag{9}
$$
This proves (1) by increasing $C$.

## 4. Comparing the two extreme labels

At time $n$ choose the ends of the ordering above. Let $H$ be the waiting time until their counts agree, zero if already equal. For $u\ge0,v\ge1$,
$$
 \Pr(H>u+v)\le\Pr(T_I>n+u+v)\le\Pr(H>u)+C_2 w_n/\sqrt v.                  \tag{10}
$$
Indeed $S(u)=\sum_i s_i(u)$ is their signed difference, so $S(H)=0$. Bounded-time optional sampling gives $\mathbb E[S(u)\mathbf1_{\{H\le u\}}\mid\mathcal F_n]=0$. Thus (7) bounds the expectation of $\mathbf1_{\{H\le u\}}\sum_i |s_i(u)|$ by $O(w_n)$. At time $n+u$ apply (5) to all original adjacent pairs with the second bound of (7). This proves (10) without any assumption that paths preserve their initial order.

Take $n\to\infty$ with $CL\le n=o(t)$ and put $v=\lfloor\epsilon t\rfloor$, $u=t-n-v$ for fixed $0<\epsilon<1/2$. By (6) the bounding first-hit probabilities in (10) are asymptotic to $\mathbb E G(R_n/\sqrt{t-n})$ and $\mathbb E G(R_n/\sqrt u)$ respectively, with zero contribution from $R_n=0$. Since $G$ is increasing and concave with $G(0)=0$, replacing either time by $t$ causes relative error $O(\epsilon+n/t)$. Also $G(x)\gg x/(1+x)$, hence
$$
                     \mathbb E G(R_n/\sqrt t)\gg\Lambda_I/(\sqrt t+n)
$$
by $R_n\le n$ and (1). The error in (10) relative to this bound is $O_\epsilon(n^{-1/2}+\sqrt{n/t})$ by (9). Send $\epsilon$ to zero and take $n=n_D$ to get (3).

## 5. A moment bound for sparse families

Write $b=|I|$. The range changes by at most one at each step. For $x\ge4$, the probability of reaching $x/2$ by time $n$ is at most $2\Lambda_I/x$ by the nonnegative submartingale inequality. At the first such time the range is at most $x/2+1$. To reach $x$ at time $n$, some ordered pair must subsequently have a signed increase at least $x/4$. Its signed difference is a bounded-increment martingale even conditionally on the stopped history. Summation over at most $b^2$ pairs gives
$$
 \Pr(R_n\ge x)\le \frac{2\Lambda_I}x\min(1,b^2 e^{-x^2/(32n)}).
$$
Integrating $3x^2$ times this bound, splitting at $\sqrt{64n\log b}$ and using the uniform lower bound on $\Lambda_I$ for the bounded segment, gives
$$
                 \mathbb E R_n^3\ll n(1+\log b)\Lambda_I,\qquad n\ge1.
$$
Use $0\le\gamma_0 x-G(x)\ll x^3$ for $x\ge0$. Under the premise of (2) choose $n=\lceil CL\rceil+\lceil\sqrt{t/(1+\log b)}\rceil$. Then $n\to\infty$ and $n(1+\log b)=o(t)$. The argument of Section 4 with this $n$, followed by (1) and the third moment bound, proves (2), including bounded $D$.

## 6. Families of polynomial size

Suppose $|I|\ge D^\delta$. Form the tree of classes $i\bmod\ell^j$ for $0\le j\le h=\lceil\log_\ell D\rceil$. Let $r$ be the maximum height of a complete binary subtree allowing skipped levels. A node of rank at most $r$ has at most one child of rank $r$, since two such children would give rank $r+1$. Induction on the height bounds the number of leaves by $\sum_{j\le r}\binom hj(\ell-1)^j$. For $0<z<1$ this is at most $z^{-r}(1+(\ell-1)z)^h$. Take $z$ sufficiently small in terms of $\delta$ to deduce $r\gg_\delta L$.

Fix such an embedded tree with exactly $r$ designated splits on every path. At a split after $j$ levels the two children have distinct residues because the endpoint difference is $m^{K_j}d(i-i')/\ell^j$ and both $m,d$ are units. Before the next digit each child has uniform residue. The two cannot both have residue zero. One adaptive path chooses the larger nonzero-branch indicator and a second path the smaller, breaking ties deterministically. Their conditional means at a split are $1$ and $1-2/\ell$ respectively. Between splits use a prescribed continuation of the current node, with conditional mean $p=1-1/\ell$. Future choices do not change any past branch. After depth $h$ follow the chosen labels. There are exactly $r$ splits per path even if the split times differ. For $n\ge h$ the sums of predictable means are $pn\pm r/\ell$. Thus by the martingale maximal bounds,
$$
 \mathbb E R_h\ge2r/\ell,\qquad
 \Pr(R_n<r/\ell)\le 2\exp(-r^2/(8\ell^2 n)).
$$
For $t=o(L^2)$ use $n=\max(t,h)$ to see that $\Pr(T_I>t)\to1$. At $n=n_D$ the same bound gives convergence of the right side of (3) to one. Subsequences with $t\gg L^2$ are covered by Section 4. This proves the full deadline assertion.

For a general sparse set the time restriction in (3) matters. Let $I=\{0,\ell^k\}$, $D=\ell^k+1$ and $t=\lfloor k/2\rfloor$. Through the first $k$ rounds counts agree but endpoints differ. Hence $\Pr(T_I>t)=1$. The signed gap has second moment at most $n_D$ at the later time, so Jensen's inequality gives
$$
 \mathbb E G(R_{n_D}/\sqrt t)\le G(\sqrt{n_D/t})\to G(\sqrt{2C\log\ell})<1.
$$
