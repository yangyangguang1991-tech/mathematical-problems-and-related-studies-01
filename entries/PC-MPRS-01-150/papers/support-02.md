# Moving offsets and effective approximation in Problem 14.2

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-150](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-150) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The [accompanying paper on counted coalescence](support-01.pdf) proves the fixed-offset formula (P1) under the assumptions of [Petojević and Tamura, Problem 14.2](https://arxiv.org/pdf/2611.39424v1#page=113). This supplement uses those assumptions, including the finite absorption condition. The system is fixed, but the nonzero offset $c\in d\mathbb Z$ may vary. Let $A_c$ denote the time of agreement of both count and endpoint, $M_c$ the total number of departures from equal counts and $\Lambda_c=\mathbb E M_c$. Write
$$
 \sigma^2=2(\ell-1)/\ell^2,\qquad G(u)=2\Phi(u/\sigma)-1,\qquad
 \gamma_0=G'(0)=\frac{\ell}{\sqrt{\pi(\ell-1)}}.
$$

**Claim.** For every sequence with $\log(2+|c|)=o(t)$,
$$
                  \Pr(A_c>t)\sim\gamma_0\Lambda_c/\sqrt t.                \tag{1}
$$

This is a relative estimate, uniform on every prescribed subexponential envelope. [Leen](https://doi.org/10.5281/zenodo.23268753) treats subexponential offsets for the binary shortcut map. [Ladin, Theorem 1](https://doi.org/10.5281/zenodo.25026969) gives the fixed-offset coefficient for canonical representatives. Here we explain the extension to the signed systems in Problem 14.2.

## 1. The first zero of the gap

Let $\tau_0$ be the first time the count gap reaches zero from a positive gap $s$ and any integer relation offset $D$. For the first hit we need no admissibility restriction on $D$. Uniformly in $s\ge1$ and $D\in\mathbb Z$,
$$
                 \Pr_{s,D}(\tau_0>v)=(1+o(1))G(s/\sqrt v).                \tag{2}
$$
For scaled gaps tending to a positive finite limit this is Section 7 of that paper. For scaled gaps tending to infinity the maximal martingale inequality gives probability tending to one. Suppose $s/\sqrt v\to0$. Stop first at zero or $h=\lceil\epsilon\sqrt v\rceil$. The chance of hitting $h$ is $s/h$ and the expected time is $O(sh)$. Requiring a further $v$ steps without a hit of zero gives the lower bound $(s/h)(G(\epsilon)+o(1))$. For the upper bound discard an initial duration above $\eta v$ and require survival from $h$ for $(1-\eta)v$ steps. This gives
$$
 \frac{s}{h}\left(G(\epsilon/\sqrt{1-\eta})+o(1)\right)
                             +O(sh/(\eta v)).
$$
After division by $s/\sqrt v$, let $v\to\infty$, then $\eta=\sqrt\epsilon$ and $\epsilon\downarrow0$. Both bounds tend to $\gamma_0$. These alternatives exhaust subsequences and prove uniformity.

## 2. Waiting before measuring the gap

Set $L=\log(2+|c|)$ and $n=\lceil\sqrt{Lt}\rceil$. We have $L=o(n)$ and $n=o(t)$. In the notation of (P3), set the normalized offset $z_j$ to zero after absorption. The unweighted drift gives
$$
 \mathbb E|z_j|^{2q}\le\phi(2q)^j |c|^{2q}+C_R^{2q}/(1-\phi(2q)).
$$
Thus from $k=\lceil C L\rceil$ onward this expectation is bounded uniformly for a sufficiently large fixed $C$. The signed count difference is a martingale starting at zero with jumps at most one, hence $\mathbb E S_k\le\sqrt k$ for its absolute value. Applying (11) at time $k$ gives $\Pr(A_c>n)\ll(1+\sqrt k)/\sqrt{n-k}=o(1)$. By Cauchy–Schwarz,
$$
 \omega_n=\mathbb E[\mathbf1_{\{A_c>n\}}(1+|z_n|^q)]=o(1).
$$
Equations (6) and (P5) now give $0\le\Lambda_c-\mathbb E S_n\ll\omega_n$. Also $\Lambda_c\ge2/\ell$ uniformly. Indeed the first $\nu_\ell(c)$ digits of the two paths agree and the remaining difference at that time is $m^{K_j}c/\ell^j$ for $j=\nu_\ell(c)$, which is nonzero modulo $\ell$. The next digit gives a departure with probability $2/\ell$.

## 3. Controlling the error in linearization

At positive gap $s$ the two possible nonzero increments are opposite and equally likely. Thus the conditional increase in the cube of the absolute gap is at most $3s$. At zero the increase is exactly the departure indicator. Summing and using (6) gives
$$
                       \mathbb E S_n^3\le(3n+1)\Lambda_c .
$$
For $x\ge0$ we have $0\le\gamma_0 x-G(x)\le C x^3$ by integrating the Gaussian density bound. Consequently for $v\asymp t$,
$$
                    \mathbb E G(S_n/\sqrt v)\sim\gamma_0\Lambda_c/\sqrt v. \tag{3}
$$
The error relative to $\Lambda_c/\sqrt v$ is $O(n/v)+o(1)$, which allows the full subexponential range.

## 4. Equality of counts versus true merger

Let $H$ be the additional time from $n$ to the first count equality, including $H=0$ when the counts already agree. For $u\ge0$ and $v\ge1$,
$$
 \Pr(H>u+v)\le\Pr(A_c>n+u+v)\le\Pr(H>u)+O(\omega_n/\sqrt v).             \tag{4}
$$
To prove the upper estimate orient the signed difference $Z$ to start nonnegative at $n$. On $\{H\le u\}$ the expectation of $Z_{n+u}$ multiplied by the event indicator is zero by bounded-time optional sampling at $H\wedge u$. The expected excess $|Z_{n+u}|-Z_{n+u}$ is bounded by the expected remaining departures after $n$, which is $O(\omega_n)$. Also
$\mathbb E[\mathbf1_{\{A_c>n\}}(1+|z_{n+u}|^q)]\ll\omega_n$
by the conditional drift. Apply (11) at $n+u$ on the event of the hit and sum. This proves (4).

Take $v=\lfloor\eta t\rfloor$, $u=t-n-v$. Use (2) conditionally at $n$ on positive gaps, then (3). The lower bound gives limiting lower ratio one in (1), while the upper ratio is at most $(1-\eta)^{-1/2}$ in the limit. Let $\eta\downarrow0$. The argument applies to any sequence in a prescribed envelope, giving the stated uniformity.

## 5. Computing the coefficient

For fixed $c$ an alternative to the sharper error in Section 9 of that paper is obtained by dropping the exponential decay in the offset moment. Let
$$
 J_c=|c|^{2q}+C_R^{2q}/(1-\phi(2q)),\qquad L_n=\mathbb E S_n.
$$
Cauchy–Schwarz, (P5) and (P6) yield
$$
 L_n\le\Lambda_c\le L_n+C_N\sqrt{2(1+J_c)B_c}\ n^{-1/4}.                  \tag{P7}
$$
The [enclosure program](../rechecks/effective.py) instead uses the computed surviving mass and a rational upper bound for the weighted moment at time $n$. It verifies the word witnesses required by the finite condition for the example systems. Without a guarantee of absorption, a search for a missing witness need not terminate. A small test depth is useful for checking arithmetic and rarely gives a narrow interval.
