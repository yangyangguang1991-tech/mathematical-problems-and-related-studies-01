# Full initial cycle counts and Dickman discrepancy beyond the register length

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-243](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-243) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This extends the [single-shuffle result](support-02.md). Throughout $N=2^d,\ d\ge300$. Write $X=(C_j)_{1\le j\le b}$ for counts from a single fair feedback shuffle, $X^*=(C_j^*)_{1\le j\le b}$ for the independent binomials with parameters $(I_j,2^{-j})$, and $V_b=d_{\rm TV}(X,X^*)$.

**Theorem.** We have

$$
V_b\le 20 b^3/N. \tag{6}
$$

Moreover with $q=\log_2 d$, for $a\in[1/3,1/2],\ b\le N^a$,

$$
V_b\ll (dq)^{2/(2-3a)}b^2/N. \tag{7}
$$

Implicit constants are absolute. For every $300\le b\le N^{1/4}/100$, and also eventually as $b\to\infty,\ b=o(N^{1/3}/(d\log d)^{2/3})$, the unique maximizing point of the full truncated cycle mass against Dickman is $4/b$, with positive signed discrepancy. In these ranges

$$
\left|d_K(S_b/b,F)-\left(\frac{671}{105}\Omega_b-\frac{4c}b\right)\right|
 \le V_b,\qquad
 d_K(S_b/b,F)\sim\frac{251c}{105 b}\quad(b\to\infty).
$$

Equation (7) also implies $S_b/b\Rightarrow F$ for $b\to\infty,\ b=o(\sqrt N/(d\log d)^2)$.

**Attribution.** The forced-closure, root averaging and empirical entropy estimates used below are adaptations of C. D. Long, [version 2, Section 3](https://hexagonmath.org/pdf/2612.00084v2) and [Section 11, pp. 17–20](https://hexagonmath.org/pdf/2612.00084v2#page=17). His Theorem 11.1 compares the counts on $2d,\ldots,b$ to independent Poisson variables. We keep all lengths starting at one, compare with independent binomials, include roots shorter than $d$, and use the entropy parameter appropriate to $a=1/3$. The proof is given here because the initial range and the law of the target vector affect the sharp constant.

## 1. Estimates for independent seed words

A context is a length-$(d-1)$ cyclic substring. A word is called simple in this note when its contexts are distinct. Every simple word is primitive. An admissible collision in a seed means equal contexts **with different preceding bits**. Let $\delta_s$ be the probability of some such collision in a fair random binary word of length $s>d$. Then

$$
\delta_s\le s(s-1)/N. \tag{8}
$$

Indeed for a nonzero shift $u\bmod s$, equality of two windows of length $t=d-1$ imposes equalities between positions $i$ and $i+u$ for $t$ consecutive starting positions. In the full cyclic shift the position orbits are the residue classes modulo $g=\gcd(s,u)$. Each orbit contributes independent equalities except that one is redundant if its entire orbit of edges is present. If $s-t\le g$, the consecutive omitted origins leave at most one omission per orbit, so the present edges imply equality on every orbit. This forces equal preceding letters and rules out an admissible collision. If $s-t>g$, the omitted origins meet every orbit, and the rank is $t$. The collision then costs at most $2^{-t}=2/N$. Take the union bound over pairs. In particular any primitive seed with a repeated context has an admissible collision somewhere. Otherwise equality of the preceding letters could be iterated backwards to give a period. For $s\le d$ all primitive words are simple by Section 1 of [the short-cycle analysis](support-02.md).

For independent seed words of lengths $r\le s,\ s\ge d$, the probability of a cross match is at most $2rs/N$. Given the first word, a specified context in the second has $d-1$ independent bits. For two distinct primitive necklaces of lengths $r\le s<d$ the same bound holds for the event that two independent seeds are such necklaces and share a context. Here is the rank argument, in the spirit of Long, Appendix A. Choose the starts and put $g=\gcd(r,s)$. Equating the first $r+s-g$ letters imposes $r+s-g$ independent equalities. The first $s$ fix the entire second word from the first. The remaining $r-g$ impose $x_i=x_{i+s}$ cyclically in the first word for $0\le i<r-g$, omitting exactly one origin per residue class modulo $g$. These form a forest and imply a common periodic extension. Thus matching at this or greater length is impossible for distinct primitive necklaces. At shorter lengths the initial constraints are all independent and matching costs $2^{-(d-1)}$. Sum over $rs$ choices of starts.

## 2. The cost of reusing a context at closure

Consider one actual cycle of length $s>d$ or two distinct simple actual cycles of lengths $r\le s,\ s\ge d$, respectively. In the second case we count ordered pairs also for equal lengths. Put $L=s$ or $r+s$. Root each circle at a position. All length-$d$ windows are distinct. Every context occurs at most twice since there are two possible preceding bits. Let $m$ be the number occurring twice. The ordinary measure of an admissible rooted word or ordered pair is $2^{-(L-m)}$, the probability of the constraints on the $L-m$ distinct feedback bits. Summing these weights counts the expected numbers of cycles or pairs multiplied by $s$ or $rs$. A word is admissible when its state windows are distinct and all the feedback prescriptions are consistent.

Generate the longer rooted word by first choosing $d$ independent fair bits and then following $s-d$ ordinary feedback steps, sampling a fair bit at each previously unqueried context. Prescribe the next $d$ output letters to be the initial state. At a new closing context fix the required feedback value at no cost. At a known context require consistency. Reject repeated states among the first $s$ windows or any intersection with earlier marked states. For two circles first generate the shorter one. If $r\ge d$, do this by the same procedure with length $r$. If $r<d$, simply sample $r$ independent fair letters and keep only primitive words, fixing all $r$ queried feedback values to the required values. In the latter case the probability of each rooted first word is $2^{-r}$, exactly its ordinary weight.

Let $J$ count the closing queries whose feedback bit was already known. For an admissible rooted family the sampled probability is its ordinary measure times $2^{-J}$. Indeed a length-$s$ stage contributes $d$ random initial letters and one fair bit for each new open step. The number of new feedback bits counted in the ordinary measure equals the number of new open queries plus $d$ minus the number of already known closing queries. This establishes the ratio, also for the shorter stage.

On averaging over the roots of a fixed admissible unrooted family, one has $\mathbb E J\le2dm/L$. For one cycle each of the two occurrences of a duplicated context has chance $d/s$ to fall in the closing arc. For two simple cycles only the second can have a known closing query, with mean $dm/s\le2dm/L$. Thus by Jensen the ordinary mass at fixed $m$ is at most $2^{2dm/L}$ times the sampled mass. The event $m\ge1$ for a retained family has sampled probability at most $\delta_s$ for one circle or $2rs/N$ for two simple circles. To justify this last statement, couple the procedure to independent seed words, exposing the same initial letters and fresh output letters until the first repeated context. During closure the forced output letters are exactly the initial letters in the cyclic seed. At the first repeat, the letters of the two contexts and their preceding bits already agree with the corresponding letters of the seeds. In a retained single circle the preceding bits must differ, since otherwise a state has repeated before the cycle closes. Thus the first repeat is an admissible seed collision in (8). In a retained pair of simple circles it must be a cross match. A directly sampled short word is itself the first seed. Discarding failed attempts only lowers this bound.

For a fixed admissible family choose a uniform position among its $L$ letters and read cyclically on its own circle, obtaining a stationary process. The base-two entropies $H_j$ of its $j$-letter blocks satisfy $H_d=\log_2 L$ and $H_d-H_{d-1}=2m/L$ by the multiplicities above. Successive increments decrease because conditioning on more previous letters reduces entropy. Consequently $2dm/L\le\log_2 L$, and the ordinary mass for $m\ge1$ is at most $L$ times the corresponding sampled probability.

## 3. Total variation

Start with all simple necklace indicators. Apply the dependency comparison (2) from the companion. For every length pair $r\le s\le b$ the product sum is at most $2/N$, by counting both roots and applying the two-word seed estimate in Section 1 then dividing by $rs$. For $s\ge d$ the joint sum is at most $2L/N\le4b/N$ by Section 2. For $s<d$ the joint weight on any compatible pair is at most $2b$ times the product since $m\le L\log_2L/(2d)\le\log_2(2b)$. Thus all pairs together cost at most $12b^3/N$ in (2). The additional cost for actual cycles with repeated contexts is at most $\sum_{d<s\le b}\delta_s$, since one divides the rooted estimate from Section 2 by $s=L$. The independent model must also include primitive necklaces with repeats. Their total success probability is at most $\sum_{d<s\le b}\delta_s/s$, by counting their possible rooted seed words. Each of these two sums is at most $b^3/N$ by (8). These estimates imply (6).

## 4. Refinement for large lengths

We give the details of the entropy refinement for $b\le N^a$. Write $Q(m)$ for the ordinary rooted mass at fixed $m$ from Section 2. If $L<4d^2$, the cost factor $L$ already suffices. Otherwise let

$$
h=\lfloor\log_2(L/(dq))\rfloor,\qquad M=2^h,\qquad
 t=\log_2 L-h,\qquad \kappa=(2d-3h)/h.
$$

Then $2\le h\le ad,\ \kappa\ge1$. The binary $h$-block count vector, summed across the one or two circles, has at most $\binom{L+M}{M}$ possibilities. For a fixed such vector record the first $h-1$ letters on each circle (cyclically extended if necessary), then for each length-$(h-1)$ string list the next letters following its occurrences in the ordered traversal. Within each list the frequencies are given by the count vector. This is an injective encoding by reading off successive letters from the lists. The logarithm of the number of lists is at most $L(H_h-H_{h-1})$, by the binomial entropy bound $\binom nk\le2^{nH_2(k/n)}$ where $H_2(x)$ here denotes binary entropy. The initial letters cost at most $2h$ bits.

By stationarity, $H_h-H_{h-1}\le H_h/h$ and $H_h\le\log_2L-2m(d-h)/L$. Multiplying the resulting word-count bound by $2^{-L+m}$ gives

$$
\log_2 Q(m)\le \frac{Lt}{h}+M\log_2(e(1+L/M))+2h-\kappa m
 \le \frac{Lt}{h}+\frac{4L}{d}-\kappa m.
$$

For the last bound use $L/(2dq)<M\le L/(dq)$, $\log_2(e(1+2dq))\le 3q$, and $2h\le L/d$. With $m_0=\lceil (Lt/h+5L/d)/\kappa\rceil$, the sum over $m\ge m_0$ is at most $2^{1-L/d}\le2N^{-4}$. For smaller $m$ the closure factor has logarithm at most

$$
\frac{2dm_0}{L}\le\frac{2d}{2d-3h}\left(t+\frac{5h}{d}\right)+\frac{2d}{L}
 \le \frac{2}{2-3a}\log_2(dq)+O(1).
$$

Thus one may replace the factor $L$ in Section 2 by $\Pi=O((dq)^{2/(2-3a)})$, at the added cost $2N^{-4}$ per length pair or length in rooted mass. For every $s>d$ divide the refined bound by $s$ and sum $\Pi\delta_s/s\ll\Pi b^2/N$. For pairs with $s\ge d$ divide by $rs$ and sum $2\Pi/N$. The short pairs with $s<d$ cost at most $2(2+4d)b^2/N$, using $2d$ in place of $2b$ for the joint weight ratio. This proves (7), with the added costs negligible.

## 5. Transfer of the maximum

The independent binomial endpoint gap in the companion proof exceeds $0.004 e^{-H_b}$ for $b\ge300$. For $b\le N^{1/4}/100$, (6) gives $b V_b\le 20\cdot10^{-8}<0.00055$. Thus $V_b<0.001 e^{-H_b}$. For the growing range in the theorem, (7) with $a=1/3$ gives $V_b=o(1/b)$. Taking inverse images of half-lines controls the absolute change at either endpoint by $V_b$, so the maximizing endpoint persists. The last convergence claim follows directly from (7) with $a=1/2$. This is an unconditional deduction from the estimates proved here.
