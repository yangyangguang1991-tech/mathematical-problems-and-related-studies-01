# Geometric orbits and earlier independence criteria

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-180](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-180) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## The fixed-step problem

Fix $d\ge2$. The exponents in the three functions of Section 1 are $1,d,d^2,\ldots$. The question in [Haruki Ide's dissertation, Section 1.2](https://koara.lib.keio.ac.jp/xoonips/modules/xoonips/download.php/KO50002002-20225913-0003.pdf?file_id=171234#page=19) allows multiplicatively dependent algebraic arguments in the punctured unit disk. The goal is a criterion for joint algebraic independence of the Fredholm values, the products and the Lambert sums at all those arguments.

The distinction between geometric and nongeometric exponents matters. [Tanaka, pp. 487–488](https://ir.library.osaka-u.ac.jp/repo/ouka/all/11059/1715ojm.pdf#page=2) excludes geometric progressions before stating Theorems 2 and 3. His implication from independence of one family to independence of three families therefore cannot be applied directly here. The [proceedings paper by Kurosawa, Tachiya and Tanaka, equation (3)](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1874-09.pdf#page=2) assumes $R_1^2\ne R_0R_2$. Our sequence $R_k=d^k$ satisfies equality. The authors also describe more general criteria at an algebraic point in their [journal article](https://doi.org/10.1007/s00605-014-0617-3). The restriction just cited applies to the displayed recurrence in the proceedings paper. We make no claim of priority over the general criteria.

## Which conclusions require which hypotheses?

**One family.** Loxton and van der Poorten studied the fixed-step Fredholm family. See [Theorem 3](https://doi.org/10.1017/S1446788700011472) and the discussion of Fredholm series and derivatives in [Adamczewski and Faverjon, Theorem 1.5](https://arxiv.org/pdf/2611.12396v1#page=5). A criterion for those values alone still leaves the products, Lambert sums and mixed relations to be considered.

**Functions in one class.** Sections 2–4 group arguments by multiplicative dependence. Within a class, powering removes the part of each root of unity supported on the primes dividing $d$. After this reduction the exponents $m_i$ satisfy $d\nmid m_i$. For composite $d$ some of them may still have a nontrivial common factor with $d$. The two matrices in the paper record the coefficients of the Fredholm polynomials and the intersections of the root sets of the product factors. In Section 5 the additive and multiplicative rational difference equations are the two obstructions in [Kubota's criterion as stated by Väänänen, Theorem K](https://arxiv.org/pdf/1507.02510#page=3).

**Values and relations.** [Corollary 3.5 of Adamczewski and Faverjon](https://adamczewski.perso.math.cnrs.fr/MahlerFiniteAutomata_Final.pdf#page=11) requires a regular point and an admissible pair. In the one-variable system the orbit stays inside the punctured unit disk, avoids all zeros and poles of the rational factors and tends to zero. For different classes, [Theorem 1.1(b) of their preprint](https://arxiv.org/pdf/2611.12396v1#page=3) requires pairwise inequivalence of the associated pairs. The representatives of distinct classes are pairwise multiplicatively independent. Section 6 then recovers the relations from the additive kernels and the saturated lattice of multiplicative relations.

## Cyclotomic products

In [Bundschuh and Väänänen, Theorem 1.3 and Problem 1.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DE71B6F97E493AE1AC3C277835C73F8E/S0004972715001550a.pdf/arithmetic_properties_of_infinite_products_of_cyclotomic_polynomials.pdf#page=2), the known index set consists of positive integers coprime to $d$. The proposed set is unchanged for prime $d$ and is the set of all positive integers for composite $d$. With the convention $\Phi_1(z)=1-z$, write

$$
 F_{d,\ell}(z)=\prod_{k\ge0}\Phi_\ell(z^{d^k}).
$$

For $|z|<1$, factoring each digit polynomial into its cyclotomic factors gives

$$
 \prod_{\substack{\ell\mid d\\ \ell>1}}F_{d,\ell}(z)
 =\prod_{k\ge0}\frac{1-z^{d^{k+1}}}{1-z^{d^k}}
 =\frac{1}{1-z}.
$$

For composite $d$ every index on the left belongs to the proposed set. For prime $d$ the index $d$ is excluded. This explains why the same identity gives a counterexample only in the former case.

[Moser, p. 37, equations (2) and (5)](https://oeis.org/A000695/a000695.pdf#page=1) gives the step-four identity. [Qiaochu Yuan's explanation of the base expansion product](https://mathoverflow.net/questions/226945/unusual-digit-sets-that-allow-finite-expansions-for-all-positive-and-negative) gives the telescoping argument for general bases in a discussion of digit sets. The cyclotomic factorization above connects that argument to Problem 1.4. Section 7 treats the additional rank question. Its basis uses the indices with $d\nmid\ell$, which gives $N-\lfloor N/d\rfloor$ basis elements among the first $N$ products. The proof at algebraic arguments also uses specialization.
