# Product weights and joint weights in prime predecessors

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-239](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-239) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## The estimate used for the range

The limiting-constant paper uses a fixed number of distinct prime factors of a prime predecessor. Each factor lies in a fixed interval on a logarithmic scale, bounded away from zero and with the whole rectangle inside the simplex. Only one slot needs a varying mark. Equation (2) of the paper on the limiting constant gives the stronger conclusion for a product of independent slot weights. The proof interpolates a bounded multiplicative function and uses [Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815#page=2) with the same sieve threshold at both ends of a dyadic interval. The theorem explicitly permits dependence on the scale. The unmarked and single-mark versions are the only prime-factor distribution estimates needed in that argument.

The weighted range estimate and sparse-layer estimates use classical sieve results. The limiting constant and the sharper extremal comparison use the preprint of Hughes as a mathematical input. Its [Lean development](https://github.com/scottdhughes/chowla-shifted-primes-lean/tree/3bf815d9b2b0d058bfa353e9a12ff611e55888d8) has its own stated hypotheses. No local verification of that development is claimed.

## A separate extension to joint weights

Fix $d\ge 2$ and $\varepsilon>0$. Take $d$ prime intervals with lower endpoints at least $x^\varepsilon$ and the product of their upper endpoints at most $x^{1-\varepsilon}$. Sum over ordered tuples of distinct primes $\ell_i$ in these intervals. Write $L=\prod_i\ell_i$. A complex coefficient $\beta$ of modulus at most one can depend on $x$ and jointly on $\ell_2,\ldots,\ell_d$. It must be independent of $\ell_1$, the outer prime, the test integer and all internal graph marks. Write

$$
 f_\beta(n)=\sum_{\boldsymbol\ell}\beta\,{\bf1}_{L\mid n},\qquad
 C_\beta=\sum_{\boldsymbol\ell}\frac{\beta}{L}.
$$

The separate hypothesis under consideration, for fixed nonnegative $\Phi\in C_c^\infty((0,\infty))$, is

$$
 \sup_{\mathcal I_i,\beta}
 \left|\sum_{p\ {\rm prime}}\Phi((p-1)/x)
     (f_\beta(p-1)-C_\beta)\right|=o_{d,\varepsilon,\Phi}(x/\log x).
$$

This is an absolute error. The main term can vanish. Permuting the distinguished slot is harmless. Neither a growing dimension nor a shrinking interior margin is included. No conclusion about the finite maximum, the range or the sparse layers in this entry relies on this additional joint-weight estimate.

## Attribution and limits

[Plasma AI, Theorem 2.1](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/paper/totient_iterates.tex#L103-L120) treats up to three slots with one unweighted. Its [Section 6.1](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/paper/totient_iterates.tex#L419-L445) discusses lifting the distinctness restriction and placing coefficients in the remaining Dirichlet polynomial. Its [two-sided correlation blueprint](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/blueprint/two_sided_correlation.md#L1182-L1196) discusses bounded joint weights for arbitrary fixed dimension. These ideas have prior sources. Compare the [formal statement and comments](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/Erdos408/TwoSided.lean#L20-L41) separately.

The relevant analytic arguments are in [OpenAI, The Poisson–Dirichlet law for prime predecessors](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf), especially [the correlation argument](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/06-correlations.tex), and [Weighted dilation graphs, smooth shifted primes and totient fibers](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/paper.pdf).

Unweighted weak convergence alone cannot control arbitrary bounded oscillating coefficients. The endpoint norm estimate does survive the insertion of weights. Indeed, the sum of $|\beta|/L$ is bounded by the product of the reciprocal prime sums in the fixed intervals. Up to $x^A$, at most $A/\varepsilon$ prime factors can exceed $x^\varepsilon$, counting multiplicity. Hence $f_\beta$ is uniformly bounded on every fixed power range. To pass from this observation to the displayed estimate one must still check the frequency ranges and the final summations uniformly. In particular the unweighted prime slot must remain available. This note leaves the arbitrary joint-weight estimate as a separate hypothesis. A general array of joint weights need not be a sum of boundedly many products of one-variable weights with bounded coefficients.

## Estimates for joint weights

Let $D_x(b)$ be the signed sum in the displayed estimate multiplied by $(\log x)/x$, with coefficient $b$ in place of $\beta$. Allow $b$ to depend on all the prime slots for the following bounds. Define
$$
 \|b\|_1=\sum_{\boldsymbol\ell}\frac{|b(\boldsymbol\ell)|}L.
$$
Write $V_x(b)$ for the infimum of $\sum_j|c_j|$ in finite decompositions $b=\sum_j c_j\prod_i b_{ij}(\ell_i)$ on the distinct tuples, with $|b_{ij}|\le1$. Constants below can depend on the fixed parameters. For every fixed $\eta>0$,
$$
 |D_x(b)|\ll_\eta
   \inf_{b=g+h}\left((\log x)^{-1/2+\eta}V_x(g)+\|h\|_1\right).
$$
In particular the estimate holds for sums of $O((\log x)^{1/2-2\eta})$ products with bounded coefficients, up to errors tending to zero in the displayed weighted norm. A second case requires no representation by products. For $|b|\le1$ we have
$$
 |D_x(b)|\ll
    \frac{\log\log x}{\log x}
       +\sum_{L>\sqrt x}\frac{|b(\boldsymbol\ell)|}L .
$$
Thus even rectangles extending up to $x^{1/2+o(1)}$ in the product admit completely arbitrary weights. The last section gives a further range for squarefree products of small primes. All these bounds concern absolute error.

### Proof for sums of products

For each $L$, Brun–Titchmarsh gives $O(x/(L\log x))$ primes in the support in the residue class 1, since $L\le x^{1-\varepsilon}$ and $L/\varphi(L)=1+O_d(x^{-\varepsilon})$. The same bound holds for the model term. This proves the estimate for $h$. For one product, write $a_i(p)=b_{ij}(p){\bf1}_{p\in\mathcal I_i}$. Define a multiplicative function on positive prime powers as follows. For $p$ in the union of the intervals assign $(1-\sum_i z_i a_i(p))/2$ and elsewhere assign 1. Take $|z_i|\le1/d$. This ensures the bound one. To avoid an unwanted factor depending on the number of participating primes, introduce one further variable $v$ of modulus at most one multiplying the assigned polynomial on the union. On the support of the sums the degree in $v$ is bounded in terms of $\varepsilon$ since $n\ll x$. The coefficient of $z_1\cdots z_d$ at $v=2$ is $(-1)^d$ times the required sum on $n$, with repetitions excluded because the polynomial at each prime is linear.

Apply Hughes at all endpoints comparable to $x$ with one common presieving threshold $w=(\log x)^{|B_0|+3}$, where $B_0$ is the lower threshold exponent of that theorem. Partial summation with $\Phi((t-1)/x)/\log t$ and coefficient extraction by Cauchy's integral formula on the given circles cost $O_\eta((\log x)^{-1/2+\eta})$ in normalized error. Evaluation at 2 is done after extracting the bounded number of coefficients in $v$, so no theorem is applied outside its unit ball. It remains to replace the presieved count of $n$ with $L\mid n-1$ by $1/L$ times the presieved total.

For $n=1+Lm$ each prime through $w$ removes exactly one class of $m$. In an interval of length $T\ll x/L$ in $m$, adjacent Bonferroni truncations at orders $k=\lceil(\log\log x)^2\rceil$ and $k-1$ give the count after multiplication by $\prod_{p\le w}(1-1/p)^{-1}$ as
$$
 T+O\left((\log w)\left((1+w)^k+T\frac{(\sum_{p\le w}1/p)^k}{k!}\right)\right)
   =T+O_A((x/L)(\log x)^{-A})
$$
for every fixed $A$. Indeed $(1+w)^k=x^{o(1)}$ and $x/L\ge x^\varepsilon$. The same proof works for modulus one. Summation by parts and $\sum1/L\ll1$ prove the product estimate, using the comparison for the constant function as well. Linearity proves the first bound.

### Proof for arbitrary arrays near the square root

We use the classical Bombieri–Vinogradov theorem. For $q\ge1$ let $\psi(t;q,1)$ count the integers $n\le t$ congruent to $1\bmod q$ with weight $\Lambda(n)$, the von Mangoldt function. Let $X=Cx$ with $C>1$ fixed and large enough to include the support of $t\mapsto\Phi((t-1)/x)$. Put $Q=\sqrt x/(\log x)^{12}$. The maximal form in [R. C. Vaughan, *The Bombieri–Vinogradov theorem*, Section 1](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3) gives
$$
 \sum_{q\le Q}\sup_{t\le X}
 \left|\psi(t;q,1)-\frac{t}{\varphi(q)}\right|
 \ll \frac{X}{(\log X)^5}+\sqrt X Q(\log(XQ))^6
 \ll \frac{x}{(\log x)^5}.
$$
The sum includes $q=1$. Replacing the Mangoldt sum by the sum of $\log p$ over primes costs at most $O(\sqrt X(\log X)^2)$ per modulus for proper prime powers. Summing this over $q\le Q$ contributes $O(x/(\log x)^{10})$.

On the support, $t\asymp x$. Both the maximum and total variation of $\Phi((t-1)/x)/\log t$ are $O(1/\log x)$. Define
$$
 M_x=\int_2^X\frac{\Phi((t-1)/x)}{\log t}\,dt,\qquad
 S_x(q)=\sum_{p\equiv1\bmod q}\Phi((p-1)/x).
$$
Here the sum is over primes. Partial summation gives
$$
 \sum_{q\le Q}|S_x(q)-M_x/\varphi(q)|\ll x/(\log x)^6.
$$
Each $L$ occurs at most $d!$ times by unique factorization. Thus multiplying by arbitrary coefficients of modulus at most one and summing over the tuples with $L\le Q$ costs $O((\log x)^{-5})$ in normalized error. Replacing $1/\varphi(L)$ by $1/L$ costs $O(x^{-\varepsilon})$ after normalization, since $\sum_{\boldsymbol\ell}1/L$ is bounded. Replacing $M_x$ by $S_x(1)$ in that model costs $O((\log x)^{-5})$ by the term $q=1$. This gives precisely the centering in $D_x$.

For $Q<L\le\sqrt x$, hold all slots except the first fixed. After intersection with its prescribed interval the first prime lies in an interval of ratio at most $(\log x)^{12}$ with lower endpoint at least $x^\varepsilon$. The prime reciprocal sum there is $O(\log\log x/\log x)$ by Mertens' estimate. Summing the reciprocals in the other slots and using the Brun–Titchmarsh bound for $h$ above gives the same bound for this part of $D_x$. The part with $L>\sqrt x$ is bounded by a constant times its reciprocal mass with weights $|b|$. This proves the second inequality. Replacing $\sqrt x$ by $x^{1/2+\delta}$ in the upper endpoint of the intermediate interval adds at most $O(\delta)$ for $\delta\ge0$, by the same reciprocal-sum estimate.

### An extension for smooth products

An application of [Julia Stadlmann, Theorem 1](https://arxiv.org/pdf/2309.00425#page=1) allows arbitrary coefficients in a portion of the range above the square root. Fix $0<\sigma<1/40$. There is a $\kappa>0$ depending on $\sigma$ such that, if $|b|\le1$ and $b$ is supported on tuples satisfying
$$
              L\le x^{21/40-\sigma},\qquad
              \max_i\ell_i\le x^\kappa,
$$
then $D_x(b)\ll_{A,\sigma}(\log x)^{-A}$ for every fixed $A>0$. The original conditions on the intervals, $d$ and $\varepsilon$ still apply. This adds a range only when the dimension and endpoints allow products above $\sqrt x$ with all factors so small. In particular it gives no improvement there for $d\kappa\le1/2$.

Take the smoothness exponent $\delta$ given by Stadlmann with loss $\sigma/2$ and set $\kappa=\min(\delta/2,1/4)$. For all large $x$ and every $t\asymp x$ on the support of the cutoff or its derivative we have $L\le t^{21/40-\sigma/2}$ and every factor is strictly below $t^\delta$. Distinctness makes $L$ squarefree. With residue class 1, the theorem bounds the sum over these moduli of
$$
 \left|\pi(t;L,1)-\frac{1}{\varphi(L)}
             \sum_{\substack{p\le t\\p\ {\rm prime}\\(p,L)=1}}1\right|
$$
by $O_{A,\sigma}(x/(\log x)^{A+2})$ at each such $t$. In partial summation, first sum the errors over the moduli at that $t$, then integrate against $|\Phi'((t-1)/x)|\,dt/x$. This avoids taking a separate maximum in $t$ for each modulus. The total variation is bounded and the multiplicity of each modulus is at most $d!$. Every prime in the weighted sum is comparable to $x$ and exceeds the factors of $L$, so the coprimality restriction disappears from the smoothed main term. Replacing $1/\varphi(L)$ by $1/L$ costs $O(x^{-\varepsilon})$ after normalization as before. This proves the estimate.

The input here controls the primes themselves. A result about a sieve minorant alone, such as the minorant application in [David Niedbala Giraudin's preprint](https://hexagonmath.org/pdf/2611.00072v1#page=1), would require an additional argument for this two-sided estimate. The unrestricted joint-weight assertion above remains separate.
