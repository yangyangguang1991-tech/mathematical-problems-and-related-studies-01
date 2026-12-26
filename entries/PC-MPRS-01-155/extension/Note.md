# Children in a finite onyx tree and the growth of a typical family

Yang-Guang Yang · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544)

Mathematical Problems and Related Studies, Volume I · [PC-MPRS-01-155](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-155) · v1.0.0

[Local article](../papers/manuscript.pdf) · [Exact calculation](verify155.py) · [Expected output](expected.txt)

**Abstract.** In the tree on the first $N$ onyxes, the proportion of vertices with at least $r$ children is $2^{-r}+O(N^{-\log_3(3/2)})$, uniformly for integers $r\ge1$. We identify the children by parity changes with an exact correction at the beginning of the path. Write $K=\log_2 M$ and sample the parent $m$ uniformly from $1,\ldots,M$. As the child rank $r$ tends to infinity, the logarithm of the ratio of the child index to $m$ obeys a central limit theorem when $(2r-K)_+=O(K^{3/5})$. The growth factor is $9/4$ in probability when $(2r-K)_+=o(K)$. We also prove convergence in total variation to the uniform law for blocks of $O(K^{1/3})$ consecutive parity digits starting at $\lfloor K\rfloor$. The fixed-parent assertion in [Ruget, Conjecture 2](https://hal.science/hal-05886944v1/document#page=11) remains open.

## 1. A deterministic rule

The moves are $U(x)=\lceil3x/2\rceil$ and $D(x)=\lfloor x/2\rfloor$. A black bead has the form $3m-2$ and is called onyx $m$. Every other positive bead is white with a unique upward predecessor $\lfloor2x/3\rfloor$. Repeatedly taking this predecessor ends at the black seed. We use the following description of the tree from [Ruget, Theorem 1](https://hal.science/hal-05886944v1/document#page=6) and [Proposition 2](https://hal.science/hal-05886944v1/document#page=8).

For a black bead $x=3i-2>1$, take the two candidates $2x,2x+1$. Let $s$ be the exponent of $3$ in $2x+1$. Moving back $s$ times along each chain gives consecutive integers $b-1,b$ with
$$
                   b=2^s(2x+1)/3^s.
$$
Exactly one is white. The candidate that leads to the white integer wins. The seed of the winner is $3m-2$ where $m$ is the parent of $i$. Reaching the seed requires at least two backward steps. The seed is therefore at most $4(2x+1)/9$, which is strictly below $x$ for $x>4$. At $x=4$ we have $s=2$ and at least three steps. Thus the parent index is smaller than $i$.

Fix $m$ and let $X_0=3m-2$, $X_j=U^j(X_0)$. Write $\tau_l$ for the index $j\ge1$ at the $l$-th change of parity from $X_{j-1}$ to $X_j$. These indices all exist. A run of $h$ even values requires the first to be divisible by $2^h$, and a run of $h$ odd values requires one plus the first value to be divisible by $2^h$. This follows by iterating $U(y)=3y/2$ for even $y$ and $U(y)+1=3(y+1)/2$ for odd $y$.

**Exact rule.** For $m>1$ the $r$-th child has index
$$
                 s_m(r)=\frac{D(X_{\tau_{r+1}})+2}{3}. \tag{1}
$$
For $m=1$ replace $\tau_{r+1}$ by $\tau_{r+2}$.

Indeed $D(X_j)$ is black exactly at a change, by checking $X_{j-1}$ modulo four as in [Ruget, Lemmas 4–5](https://hal.science/hal-05886944v1/document#page=9). Consider the constant parity run $X_p,\ldots,X_{j-1}$ immediately before the change. Put $l=j-p$.

* For an odd run, $X_j$ is even and is the lower candidate. The upper one is $X_j+1=(3/2)^l(X_p+1)$. If $p=0$ then $X_p$ is black. If $p>0$ then $X_p$ is the image of an even number and is divisible by three. In either case $3$ does not divide $X_p+1$, so $s=l$. The lower candidate leads back to $X_p$ at that stage and wins precisely for $p>0$.
* For an even run, $X_j$ is odd and is the upper candidate $X_j=(3/2)^lX_p$. If $p=0$ then $X_p$ is black. If $p>0$ then $X_p$ is the image of an odd number and is $2$ modulo three. Again $s=l$ and this candidate wins precisely for $p>0$.

Here the winner test applies to $D(X_j)>1$. For the root the first two changes give $2,3$, both descending to $1$ and neither defining a child. All later changes from that seed pass the test. The images under $D$ strictly increase after these exceptions since $U(y)\ge y+2$ for $y\ge3$. Conversely every winner with this seed lies on this chain and gives a change. These facts prove (1). In particular loss at a nonroot parent occurs only at the first change.

## 2. Fair change words

Let $W_j(m)$ be the word of the first $j$ change indicators. It depends only on $m$ modulo $2^{j+1}$. Moreover each word occurs twice per period and occurs once among $m=1,\ldots,2^j$.

In fact the list of parities through $X_j$ runs through all binary strings of length $j+1$ once per period. The initial value $3m-2$ runs over all residues. Replacing it by a value larger by $2^j$ preserves the first $j$ parities and changes $X_j$ by $3^j$, by induction through the moves. This proves the assertion by lifting the residues one bit at a time. There are two complementary parity lists per change word. The map $m\mapsto1-m$ replaces $X_0$ by $-1-X_0$ and complements every parity since $U(-1-y)=-1-U(y)$ on the integers. Modulo $2^{j+1}$ it exchanges the two consecutive halves beginning at $m=1$. This proves the additional assertion about the initial half.

## 3. Degree distribution with a uniform error

Let $B_m(N)$ count the children of $m$ of index at most $N$. Put $\lambda=3/2$ and $\eta=\log_3(3/2)$. We claim
$$
 \frac1N\#\{1\le m\le N:B_m(N)\ge r\}
             =2^{-r}+O(N^{-\eta})\quad(r\ge1). \tag{2}
$$
The constant is absolute. In particular the limiting probability of exactly $r$ children is $2^{-r-1}$ for $r\ge0$.

Ignoring the root changes the count by at most one. For the others use (1) and split by $j=\tau_{r+1}\ge2$. The exact index cutoff is $X_j\le6N-3$. Since
$$
 \lambda^j(3m-2)\le X_j<\lambda^j(3m-1),
$$
this cutoff differs from $m\le 2N\lambda^{-j}$ by at most a bounded number of indices. The latter threshold is below $N$ for $j\ge2$. The event $\tau_{r+1}=j$ requires $r$ changes in the first $j-1$ places and a change at the last place. By Section 2 its proportion in a complete period is $2^{-j}\binom{j-1}{r}$, with a zero binomial coefficient for $j\le r$. Thus the number for this $j$ is
$$
              2N\binom{j-1}{r}3^{-j}
                    +O\left(1+\binom{j-1}{r}\right).
$$
The error follows by bounding the count and expected count in the last incomplete period by the number of qualifying residues in a full period.

Sum to $J=\lfloor\log_3 N\rfloor$. The errors total $O(2^J)$ uniformly. The contribution from all larger $j$ is $O(N\lambda^{-J}+1)$ because each such parent satisfies $X_J\le6N-3$. The same tail bound holds for the main terms using $\binom{j-1}{r}\le2^{j-1}$. Finally
$$
     2\sum_{j\ge r+1}\binom{j-1}{r}3^{-j}
      =2\left(\frac{1/3}{1-1/3}\right)^{r+1}=2^{-r}.
$$
This proves (2). For fixed $r$ one can instead take $J=\lceil\log_\lambda N\rceil$ to get error $O_r((1+\log N)^{r+1}/N)$ in (2). All fixed moments converge because $B_m(N)\ge r$ implies $X_{r+1}\le6N-3$ and thus $m\le6N\lambda^{-r-1}$, using $3m-2\ge m$. This gives a summable geometric majorant even after multiplying the tail by any fixed power of $r$.

## 4. Growth of a family with a random parent

Choose $m$ uniformly from $\{1,\ldots,M\}$. Write $K=\log_2 M$, $x_+=\max(x,0)$ and use natural logarithms without subscripts. The child rank $r=r(M)$ is a positive integer tending to infinity.

**Theorem.** If $(2r-K)_+=O(K^{3/5})$, then
$$
 \frac{\log(s_m(r)/m)-2r\log\lambda}{\sqrt{2r}\log\lambda}
        \ \Longrightarrow\ \mathcal N(0,1). \tag{3}
$$
Under the weaker hypothesis $(2r-K)_+=o(K)$ we have
$$
                 (s_m(r)/m)^{1/r}\longrightarrow 9/4
                          \qquad\text{in probability}. \tag{4}
$$

The index $s_m(r)$ refers to the infinite tree. For $m>1$, (1) and the bounds in Section 3 give
$$
             \log(s_m(r)/m)=\tau_{r+1}\log\lambda+O(1) \tag{5}
$$
uniformly in $m,r$. The root has probability $1/M$. It will therefore suffice to study the first time the number of changes reaches $r+1$.

The fair words of Section 2 suffice for ranks below $(1/2-\varepsilon)K$ with $\varepsilon>0$ fixed. At rank $K/2$ the waiting time can exceed $K$ with substantial probability. To pass this point we bound the concentration of the residues of $X_k$ for $k$ just below $K$. This gives a deviation estimate for the next changes without assuming that they are independent of the preceding changes.

## 5. A bound for residues after $k$ steps

**Lemma.** Let $m$ be uniform on any interval of $2^k$ consecutive positive integers. In this lemma and Section 7 we allow either $X_0=3m-2$ or $X_0=m$. Write $X_0=Am+c$ with $(A,c)=(3,-2)$ or $(1,0)$. Set $Y=X_k$, $Q=2^\ell$ and $P_b=\Pr(Y\equiv b\bmod Q)$. For $k\to\infty$ and $1\le\ell=o(k)$,
$$
 Q\sum_{b=0}^{Q-1}P_b^2\le C k^2
   \exp\left(C(\ell+3)\left(\frac{\ell+3}{k}\right)^{51/100}\right). \tag{6}
$$
Here and below $C$ denotes an absolute positive constant that may change between occurrences. The estimate holds when $k/(\ell+3)$ is sufficiently large, uniformly in the starting point of the interval.

**The Fourier product.** Write $B=A3^k$, $e(x)=\exp(2\pi i x)$ and $F(h)=\mathbb E e(hY/B)$ for integers $h$. Since $X_k(m+2^k)=X_k(m)+B$ and $X_k$ increases strictly with $m$, the values of $Y$ lie in an interval of $B$ consecutive integers. Since $A$ is odd, the lifting argument of Section 2 applies to both choices. The parities $\epsilon_i=X_i\bmod 2$ for $0\le i<k$ are independent fair bits. Iterating $2X_{i+1}=3X_i+\epsilon_i$ gives
$$
 Y\equiv c\,3^k2^{-k}+\sum_{j=0}^{k-1}v_j\epsilon_{k-1-j}
 \pmod B,\qquad v_j=3^j2^{-j-1}\pmod B,
$$
where the powers of two are inverted modulo $B$. Let $\theta_j(h)\in[-1/2,1/2)$ represent $hv_j/B$ modulo one. The independent factors give
$$
 |F(h)|^2=\prod_{j=0}^{k-1}\cos^2(\pi\theta_j(h))
       \le\exp\left(-\pi^2\sum_{j=0}^{k-1}\theta_j(h)^2\right). \tag{7}
$$
The inequality follows by integrating $\tan x\ge x$ for $0\le x<\pi/2$ and using symmetry.

**Changing the modulus.** For $0\le a<Q$ put $h_a=\lfloor aB/Q\rfloor$. Expand $e(ay/Q)$ on the interval of $B$ integers above in the basis $e((h_a+v)y/B)$, $|v|\le(B-1)/2$. The coefficient at $v$ has modulus at most $C/(1+|v|)$. Indeed it is the modulus of the normalized geometric sum with frequency $(aB/Q-h_a-v)/B$. For $|v|\ge2$ the distance of its numerator to $B\mathbb Z$ is at least $|v|-1$, and for $|v|\le1$ the trivial bound is one. Parseval on the residues modulo $Q$ and the Euclidean triangle inequality now give
$$
 \left(Q\sum_b P_b^2\right)^{1/2}
   =\left(\sum_a|\mathbb E e(aY/Q)|^2\right)^{1/2}
   \le C k\max_{v\in\mathbb Z}\left(\sum_a |F(h_a+v)|^2\right)^{1/2}. \tag{8}
$$
Here $\sum_{|v|\le(B-1)/2}(1+|v|)^{-1}=O(k)$.

**Recovering a frequency from a short word.** Fix $v$ and abbreviate $\theta_j(h_a+v)$ to $\theta_j(a)$. The quantities
$$
 d_j(a)=3\theta_j(a)-2\theta_{j+1}(a),\qquad 0\le j<k-1,
$$
are integers in $\{-2,-1,0,1,2\}$ because $3v_j\equiv2v_{j+1}\pmod B$. For $a\ne b$ and $0\le j\le k/2$,
$$
 2^{j+1}(\theta_j(a)-\theta_j(b))
        \equiv 3^j(h_a-h_b)/B \pmod 1 .
$$
The right side has distance at least $1/Q-3^j/B\ge1/(2Q)$ from an integer for large $k$. Indeed $3^j(a-b)$ is nonzero modulo $Q$ and the two rounding errors differ by less than one. Consequently
$$
               |\theta_j(a)-\theta_j(b)|\ge 2^{-\ell-j-2}. \tag{9}
$$
If the words of $L=2(\ell+j+3)$ consecutive $d$'s starting at $j$ agree and $j+L\le k/2$, subtraction of the recurrences gives an upper bound $(2/3)^L$ for this difference. Since $4/9<1/2$, this contradicts (9).

Set $H=\ell+3$ and
$$
 J=\left\lfloor\log_3(1+k/(2H))\right\rfloor,\qquad
 j_i=(3^i-1)H\quad(0\le i\le J).
$$
For $0\le i<J$ the block $[j_i,j_{i+1})$ has length $L_i=2\cdot3^iH$ and is contained in $[0,j_J)$ with $j_J\le k/2$. Each block separately determines $a$ for the fixed $v$.

**Grouping the nonzero entries.** In block $i$ let $n_i$ count the nonzero entries of the word. Split their positions into groups, starting a new group whenever the gap between successive positions exceeds seven. Start afresh in each block. Let $g_i$ count the groups whose first position $s$ satisfies $s\ge j_i+7$. There is at most one other group in a block.

For every start counted by $g_i$ the preceding six entries vanish. Thus $\theta_{s-u}=(2/3)^u\theta_s$ for $0\le u\le6$. With $R=\sum_{u=0}^6(4/9)^u$, Cauchy–Schwarz gives
$$
 1\le (3\theta_s-2\theta_{s+1})^2
     \le(9/R+4)\sum_{j=s-6}^{s+1}\theta_j^2,
 \qquad 9/R+4<9.1 .
$$
The intervals $[s-6,s+1]$ are disjoint. Within each block their starts differ by at least eight. Each interval lies in $[j_i+1,j_{i+1}]$, which also gives disjointness across blocks.

Independently, $\sum_i n_i\le\sum_{j=0}^{k-2}d_j^2\le25\sum_j\theta_j^2$ by the Euclidean triangle inequality. Apply the first estimate to $19/20$ of the exponent in (7) and the second to the remaining $1/20$. Since $19\pi^2/(20\cdot9.1)>51/50$ and $\pi^2/500>1/60$,
$$
 |F(h_a+v)|^2\le\prod_{i=0}^{J-1} W_i(a),\qquad
 W_i(a)=\exp\left(-\frac{51}{50}g_i-\frac{n_i}{60}\right). \tag{10}
$$

**Counting and summing.** For $p\ge240$ and a prescribed start, the total weight from the factor $\exp(-p n_i/60)$ for one group is bounded by
$$
       \sum_{u\ge1}4^u7^{u-1}e^{-pu/60}
                  =\frac{4e^{-p/60}}{1-28e^{-p/60}}<1.
$$
There are four choices per nonzero symbol and at most seven gaps to choose from at each step. The possible group starting in the first seven positions contributes a factor at most eight, including absence. For the other groups choose a subset of starting positions and drop the constraints between groups. Every word is covered by this count, and each word in the block determines at most one $a$. Thus
$$
     \sum_a W_i(a)^p\le8(1+e^{-51p/50})^{L_i}. \tag{11}
$$

Take $S=\sum_{i=0}^{J-1}(i+J/2)^{-1}$ and $p_i=S(i+J/2)$. By integration $S\ge\log 3$, and $\sum_i1/p_i=1$. As $k/H\to\infty$, even the smallest $p_i$ eventually exceeds 240. Hölder's inequality, (10) and (11) give
$$
 \begin{aligned}
 \sum_a|F(h_a+v)|^2
 &\le\prod_i\left(\sum_a W_i(a)^{p_i}\right)^{1/p_i}
 \le8\exp\left(\sum_i L_i e^{-51p_i/50}/p_i\right),\\
 \sum_i L_i e^{-51p_i/50}/p_i
 &\le 2H\,3^{-51J/100}\sum_{i\ge0}3^{-i/50}
 \le C H(H/k)^{51/100}.
 \end{aligned}
$$
The last inequality uses $3^J\ge k/(6H)$. Substitution in (8) proves (6). The proof is asymptotic and requires no claim about a practical threshold for $k$.

## 6. From residue bounds to waiting times

Return to $X_0=3m-2$. Let $C_n$ be the number of parity changes at positions $1,\ldots,n$, with $C_0=0$. Set $k=\lfloor K-3\log_2 K\rfloor$. Remove the last incomplete block of $2^k$ parents, of probability at most $K^{-3}$. On the remaining set we have a mixture of full blocks. By Section 2, $C_{k-1}$ has the binomial law of parameters $k-1,1/2$ on this set.

For $1\le t=o(k)$ let $Z_t=C_{k+t}-C_k$. This is determined by $Y\bmod 2^{t+1}$. Under the uniform distribution on those residues its law is binomial with parameters $t,1/2$, by the parity bijection in Section 2 applied to $Y$ as the initial value. Hence the fraction of residues giving $|Z_t-t/2|\ge u$ is at most $2e^{-2u^2/t}$ for $u\ge0$. For example, the centered fair bit has moment generating function $\cosh(x/2)\le e^{x^2/8}$, so applying the exponential bound with $x=4u/t$ to both tails gives this inequality. For any subset of $b$ residues the probability on a full parent block is at most $(b/Q)^{1/2}(Q\sum P_a^2)^{1/2}$. Applying (6) with $\ell=t+1$ and restoring the discarded parents yields
$$
 \Pr(|Z_t-t/2|\ge u)
 \le K^{-3}+Ck\exp\left(C(t+4)((t+4)/k)^{51/100}-u^2/t\right). \tag{12}
$$
For $t=O(k^{3/5})$ the positive term in the exponent is $O(k^{99/250})$, whereas $u=\delta\sqrt{k}$ with $\delta>0$ fixed gives $u^2/t\gg_\delta k^{2/5}$ for any fixed bound on $t/k^{3/5}$. Thus $Z_t-t/2=o_{\mathbb P}(\sqrt{k})$, also true for $t=0$. For $t=o(k)$ with $t/\log k\to\infty$, putting $u=\delta t$ gives $Z_t/t\to1/2$ in probability.

**Proof of (3).** Fix a real $x$ and put $n=\lfloor2r+x\sqrt{2r}\rfloor$. When $n\le k-1$, the law of $C_n$ differs from the fair binomial law in total variation by at most $K^{-3}$. When $n\ge k$, we have $n\sim k$, $t=n-k=O(k^{3/5})$ and
$$
 C_n-n/2=C_{k-1}-(k-1)/2+O(1)+Z_t-t/2 .
$$
The bounded term accounts for the change at position $k$. By (12) and the binomial central limit theorem, along either range $(C_n-n/2)/(\sqrt n/2)$ tends in law to a standard normal variable. The event $\tau_{r+1}\le n$ is $C_n\ge r+1$. Its standardized threshold tends to $-x$, so its probability tends to $\Phi(x)$, where $\Phi$ is the standard normal distribution function. This proves (3) by (5).

**Proof of (4).** For $2r\le K$ the assertion follows from (3). For $2r>K$ we have $2r\sim k$. Choose an integer $t=o(k)$ with $t/(\sqrt k+|2r-k|)\to\infty$, for instance the ceiling of $\sqrt{k(\sqrt k+|2r-k|)}$. By the binomial variance bound for $C_{k-t}$ and $C_{k-1}$ and the second consequence of (12),
$$
 C_{k-t}=k/2-t/2+o_{\mathbb P}(t),\qquad
 C_{k+t}=k/2+t/2+o_{\mathbb P}(t).
$$
With probability tending to one these counts straddle $r+1$. Hence $\tau_{r+1}/r\to2$ in probability, which proves (4) by (5).

The normalization by $m$ in (3) and (4) is essential. A particular parent has probability $1/M$, so these limits alone give no change frequency for a specified seed.

## 7. A block of nearly uniform digits beyond the initial range

The same argument controls all patterns in a growing block, with either initial condition from Section 5. Let $m$ be uniform on $\{1,\ldots,M\}$. Put $b=\lfloor K\rfloor$. For any positive integer $L=O(K^{1/3})$, the distribution of
$$
              (\epsilon_b,\ldots,\epsilon_{b+L-1})
$$
has total variation distance tending to zero from the uniform law on binary words of length $L$. In particular the assertion controls sets of words that may vary with $M$.

**A bound off the zero frequency.** Work first on any full interval of $2^k$ parents as in Section 5, with $\ell=O(k^{1/3})$. We claim
$$
       \sup_{|v|\le B^{1/4}}\sum_{a=1}^{Q-1}|F(h_a+v)|^2=o(1), \tag{13}
$$
where the supremum is over integers. For $a\ne0$ compare $h_a+v$ with frequency zero. The proof of (9) still works, since
$$
          3^j(1+B^{1/4})/B\le 1/(2Q)\qquad(0\le j\le k/2)
$$
for large $k$. Hence no block for such an $a$ has the all-zero word. A group starting in the first seven places now has total weight at most $C e^{-p/60}$ by the geometric sum preceding (11). In the upper bound obtained by allowing all choices of starts, the empty choice contributes one and may be removed. Thus
$$
 \sum_{a=1}^{Q-1}W_i(a)^{p_i}
 \le (1+C e^{-p_i/60})\exp(L_i e^{-51p_i/50})-1=o(1)
$$
uniformly in $i,v$. Indeed $\min p_i\to\infty$ and $L_i e^{-51p_i/50}\le 2H\,3^{-51J/100}=O(k^{-1/150})$. Hölder's inequality gives (13) since the reciprocal exponents sum to one.

**A smooth cutoff.** To avoid the factor $k$ in (8), let $y_0$ be the first value of $Y$ on the interval and put $x=(Y-y_0)/B\in[0,1)$. For fixed $0<\delta<1/2$ use
$$
 w(x)=\min(1,x/\delta,(1-x)/\delta).
$$
At most $2\delta+O(2^{-k})$ of the probability is lost by weighting with $w$. Indeed if $m$ lies $s$ places after the first parent, the bounds $\lambda^k X_0\le Y<\lambda^k(X_0+1)$ imply $|x-s/2^k|\le1/(A2^k)$.

For $0\le\alpha<1$ the periodic extension of $w(x)e(\alpha x)$ has Fourier coefficients bounded by $C_\delta/(1+v^2)$. Integration by parts on its three pieces gives this bound. The endpoint terms cancel in the first integration by continuity and periodicity, and the derivative has bounded variation uniformly in $\alpha$. The series converges absolutely to the function. Use it with $\alpha=aB/Q-h_a$. Up to a constant of modulus one, each term in $w(x)e(aY/Q)$ is its coefficient times $e((h_a+v)Y/B)$. By the Euclidean triangle inequality the norm of the vector
$$
       \left(\mathbb E[w(x)e(aY/Q)]\right)_{1\le a<Q}
$$
is $o_\delta(1)$ by (13) for the terms with $|v|\le B^{1/4}$, plus $O_\delta(\sqrt Q\,B^{-1/4})$ for the rest. Both tend to zero for fixed $\delta$.

By Parseval and Cauchy–Schwarz this norm bounds the sum of absolute differences between the weighted residue masses and the uniform masses with the same total weight. Restoring the omitted weight on both sides adds at most $4\delta+O(2^{-k})$ to that sum. Let $k\to\infty$ and then $\delta\downarrow0$. We obtain convergence in total variation to the uniform law modulo $2^\ell$, uniformly over the full parent intervals.

Now take $k$ as in Section 6 and $\ell=b-k+L=O(k^{1/3})$. The first $\ell$ parities starting at $Y$ are a bijective function of its residue modulo $2^\ell$. Projection to the final $L$ parities cannot increase total variation. Mixing the full intervals and restoring the incomplete one proves the assertion.

## 8. Rational base expansions and sources

In base $3/2$, appending a digit $d\in\{0,1,2\}$ to the expansion of $x$ gives $(3x+d)/2$ when this is integral. The least admissible digit is $x\bmod 2$ and the new integer is $U(x)$. Every such prefix can be continued. Hence the sequence of parities from a positive seed is exactly the minimal word extending its expansion. The greatest admissible digit is $1+((x+1)\bmod2)$ and the new integer is $U(x+1)-1$. Thus for uniform seeds $1,\ldots,M$, Section 7 also gives the uniform block law on $\{1,2\}$ for maximal words. Shifting the seed range by one changes total variation by at most $1/M$.

[Andrieu, Eliahou and Vivion, Conjecture 1.2](https://arxiv.org/pdf/2510.11723#page=3) asks for normality for each eligible seed. In base $3/2$ normality of the minimal word from $3m-2$ would give frequency $1/4$ for each of $01$ and $10$, hence change frequency $1/2$ and the fixed-parent growth factor $9/4$ by (1). Section 7 concerns a moving block and a varying seed. [Morgenbesser, Steiner and Thuswaldner, Main theorem](https://arxiv.org/pdf/1203.4919#page=3) counts patterns in finite expansions of integers. [Stephan, Theorem B](https://arxiv.org/pdf/2609.19007#page=4) relates automaticity of the parity word to transcendence of the rescaled orbit limit. Neither result supplies the change frequency needed for a fixed parent.

The tree, the winner criterion and the fixed-parent question are from Frédéric Ruget, [*Shortest recitations on Jane’s rosary, and the tree of its black beads*](https://hal.science/hal-05886944v1/document). See also [OEIS A358838](https://oeis.org/A358838).

Run `python verify155.py` using Python 3.11 or later. The script compares the winner rule evaluated from each child with the forward parity-change rule from each parent for five complete trees through size $531441$. It verifies the words on initial half-periods through length 16. It also tests the modular expansion and residue counts for both initial conditions in Section 5, checks the word separation and disjoint intervals with integer arithmetic, and verifies the numerical inequalities on the constants. The limiting statements follow from the proofs.
