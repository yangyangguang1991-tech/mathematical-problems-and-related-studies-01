# Removing logarithmic factors from the Thorp approximation at large cutoffs

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-243](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-243) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We use the [extended comparison](support-03.md), in particular its seed model, root averaging and entropy estimate, and the [independent binomial computation](support-02.md). We keep the same notation $d,N=2^d,b,V_b$. The estimates used from the extended comparison are proved there by adapting [C. D. Long's closure and entropy methods](https://hexagonmath.org/pdf/2612.00084v2#page=17). The additional argument below stops at several collisions and separates overlapping from disjoint matched windows.

**Theorem.** There is an absolute constant such that for all $d\ge300,\ b\ge1$

$$
V_b\ll \frac{b^2+d^{20}}{N}. \tag{A}
$$

In particular $V_b=O(b^2/N)$ whenever $b\ge d^{10}$. Uniformly along $b\to\infty,\ b=o(N^{1/3})$, the Kolmogorov discrepancy of the truncated cycle mass divided by $b$ against standard Dickman eventually has its unique maximum at $4/b$ with positive sign. In this range it equals

$$
\frac{671}{105}\Omega_b-\frac{4c}{b}
   + O((b^2+d^{20})/N)
 \sim\frac{251c}{105 b}.
$$

Also $S_b/b$ converges in distribution to standard Dickman whenever $b\to\infty,\ b=o(\sqrt N)$. No priority claim is made.

## 1. A seed with several marked collisions

It suffices for (A) to treat $b\le\sqrt N$, since total variation is at most 1. We first take all circles to have length at least $4d$. Let $L=s$ for a single circle and $L=r+s$ for a pair of circles of lengths $r\le s$. In the one-circle case a marked match is an unordered pair of distinct starting positions on the circle. In the two-circle case it is a pair of starting positions on different circles. The mark requires equality of the $d-1$ letters beginning at the two starts and inequality of the preceding letters. We consider lists of $k\ge2$ marked matches with all $2k$ starting positions different, in independent fair seed words. Write $P_k$ for the probability of existence of such a collection. We claim the following absolute bounds, with $C$ an absolute constant,

$$
\begin{aligned}
 P_k&\le (2s^2/N)^k/k!+C(sd^3/N+s^3d/N^2)
           &&\text{for one circle},\\
 P_k&\le (2rs/N)^k/k!+Crs(r+s)d/N^2
           &&\text{for two circles}.
 \end{aligned}\tag{B}
$$

Call two starts close if on the same circle at cyclic distance less than $d$. If no two starts in the collection are close, the equality constraints are disjoint, with probability $(2/N)^k$. Forgetting the preceding-bit condition and counting unordered sets of matches gives the first term in either estimate.

Otherwise some two matches together contain a close pair, even when the close pair belongs to one match. It suffices to estimate the union over such two-match configurations. Make a graph on the four starts, joining close starts. On one circle there are $O(s^3 d)$ configurations with an edge, and $O(sd^3)$ connected configurations by choosing along a spanning tree. On two circles the graph is disconnected and there are $O(rs(r+s)d)$ configurations with an edge. Each connected configuration in the one-circle case has probability at most $2/N$ by the single-pair rank argument in the proof of (8) of the extended comparison.

Every disconnected configuration has probability at most $(2/N)^2$. If there is an isolated start, its context is independent of the other three and the remaining equality costs at most $2/N$. In the case of two components of size two, the same bound by independence holds if each specified match is internal to a component. It remains to treat two cross-component matches. Unwrap each component separately using its short arc, which is valid since each uses fewer than $2d$ consecutive letter positions in a circle of length at least $4d$. Letter sets from different components are disjoint. Center local coordinates at the starts of the first match. Write $a$ and $a'$ for the signed offsets of the second matched starts in their respective components. Both have absolute value in $[1,d-1]$. The equalities are

$$
X_i=Y_i,\qquad X_{a+i}=Y_{a'+i},\qquad 0\le i\le d-2.
$$

If $a=a'>0$, the first match forces equality of the preceding letters of the second, a contradiction. For $a=a'<0$ reverse the two matches. Otherwise their bipartite equality graph consists of two matchings and has no cycle. An alternating traversal would translate an index by the same nonzero integer $a-a'$ or $a'-a$ every two steps. There are $2(d-1)$ distinct edges, each imposing an independent binary constraint since the graph is a forest. This proves the required bound and hence (B).

## 2. A stopped comparison to the seed

Let $\widehat Q$ denote the subprobability in the sampled experiment of the extended comparison, where inadmissible outcomes are discarded, and $Q$ its ordinary rooted measure. We count single admissible cycles in the one-circle case, and ordered distinct simple admissible cycles in the two-circle case. As before $m$ counts contexts appearing twice. We claim

$$
\widehat Q\{m\ge k\}\le 2^k P_k .\tag{C}
$$

Expose the experiment to the instant of the $k$-th already queried context, stopping before its output. Reject on any repeated state up to that instant or any repeat internal to a circle in the simple-pair case. At each initial word coordinate or new open query the next letter is fair, precisely as in an independent seed. At an open query already seen, the output is specified, so its likelihood against the next fair letter is at most 2. There are at most $k-1$ such queries. During closure no random letter is exposed, since the letters are the initial state repeated. At a closing query the consistency test can only reject, and new prescriptions are recorded deterministically in the history. In a seed simulation one reads independent letters during open steps, repeats the initial letters during closure, and keeps the same checks. Thus the likelihood bound $2^k$ holds for every retained stopped history. Such histories are disjoint cylinder events under the seeds, completing all unread letters freely.

At each of the first $k$ repeated contexts both preceding letters have already been exposed. They differ, since the two corresponding states are distinct. There is no third occurrence, by the same argument. The $k$ matched pairs therefore use $2k$ distinct starts, and in the two-circle case they all join different circles. This proves (C) by (B). In particular no independence of realized collisions in the shuffle is assumed.

## 3. Application of closure averaging and entropy

Take $k=\lceil\log_2 d\rceil$. Set $w=s^2/N$ for one circle, $w=rs/N$ for pairs. We restrict for now to $s\ge d^8$ and, in the two-circle case, $r\ge4d$. Then $w\le1$. The first-collision estimate of the extended comparison gives $\widehat Q\{m\ge1\}\le2w$. By root averaging the ordinary mass for $1\le m<k$ is at most $2^{2dk/L}\cdot2w=O(w)$.

Section 4 of the extended comparison bounds the ordinary mass over **any set** of $m$-values by $\Pi$ times its sampled mass plus $2N^{-4}$, since the closure bound is pointwise below its cutoff and the absolute tail bound applies above. Use $a=1/3$ for $s\le N^{1/3}$ and $a=1/2$ otherwise. In particular $\Pi\ll d^3$ in the first range and $\Pi\ll d^5$ in the second. By (B) and (C) the ordinary mass for $m\ge k$ is bounded by

$$
2N^{-4}+O\left(
 \Pi\,2^k w\left[
      2^k/k!+ sd/N+\mathbf1_{\rm single}\,d^3/s
 \right]\right)=O(w).
$$

Indeed $2^k\ll d$, and $4^k/k!$ decays faster than every inverse power of $d$. The second term in brackets costs at most $O(d^7/\sqrt N)$ after multiplication by $\Pi\,2^k$. For the last term, $s\ge d^8$ suffices below $N^{1/3}$, and $s>N^{1/3}$ suffices above. This proves $Q\{m\ge1\}=O(w)$.

## 4. Summing the errors

For pairs with $r\ge4d,\ s\ge d^8$, the ordinary joint mass just obtained becomes $O(1/N)$ after dividing by $rs$, and for single circles with $s\ge d^8$ the corresponding bound is $O(s/N)$ after dividing by $s$. Their total contribution to the comparison in Section 3 of the extended note is $O(b^2/N)$. The product of marginal probabilities over all adjacent pairs and the probabilities of non-simple primitive necklaces in the independent model together cost $O(b^2/N)$ directly by the seed estimates.

For $s<d^8$ the same proof as for (7) in the extended comparison uses $a=1/3$, since $d^8\le N^{1/3}$ for $d\ge300$. The sum of the joint and one-circle error bounds on this initial segment is $O(d^3(d^8)^2/N)=O(d^{19}/N)$. We are summing the underlying positive bounds from that proof, so no inference about subsums of a total variation distance is needed. Finally, for pairs $r<4d,\ s\ge d^8$ use its $a=1/2$ estimate. Each pair costs $O(d^5/N)$ after root division, hence in total $O(d^6 b/N)=O((d^{12}+b^2)/N)$. This proves (A).

If $b=o(N^{1/3})$ and $b\to\infty$, then $bV_b\to0$. The strict independent gap exceeding $0.004 e^{-H_b}$ from the companion proof survives perturbation of both endpoints. This yields the maximizing site and the sharp constant. If merely $b=o(\sqrt N)$, then $V_b\to0$, which together with the independent law gives weak convergence.
