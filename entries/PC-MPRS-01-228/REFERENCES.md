# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Ryan Alweiss and Sammy Luo (2017). Bounded gaps between primes in short intervals. arXiv:1707.05437](https://arxiv.org/abs/1707.05437)
2. [Bin Chen, Vishal Gupta and Yung Chi Li (2025). Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions. arXiv:2507.08296](https://arxiv.org/abs/2507.08296)
3. [A. Granville and K. Soundararajan. The number of unsieved integers up to x. Acta Arithmetica 115 (2004) · PDF p. 16](https://www.impan.pl/shop/en/publication/transaction/download/product/83116#page=16)

## Use of prior work

### Enclosed papers

The version links below identify the intended first release. The copies included here can be read offline.

- [PC-MPRS-01-222](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-222) · A general recurrence for formula (47) of Erdős · [Local copy](papers/related-222.pdf)

### Window length and arithmetic progressions

See [Alweiss and Luo, Theorem 2.3](https://arxiv.org/pdf/1707.05437#page=8), the [construction in Section 5](https://arxiv.org/pdf/1707.05437#page=17) and [Kumchev, equations (1.7)](https://tigerweb.towson.edu/akumchev/a12.pdf#page=2) to [(1.10)](https://tigerweb.towson.edu/akumchev/a12.pdf#page=3). The [13/25 preprint by Ruqing Chen](https://zenodo.org/records/25251782) states a lower bound for an interval without a progression condition. Inferring the required distribution for many moduli from this total would need an additional theorem.

### Included distribution and sieve proofs

The [distribution lemma](papers/support-04.pdf) includes the proof of [PC-MPRS-01-221, Theorem 2](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-221) used for individual primes. It combines [Chen, Gupta and Li, Theorem 1.2](https://arxiv.org/pdf/2507.08296v2#page=3) with the near-one bound in [Ren and Tsang, proof of Lemma 5.2](https://pdfs.semanticscholar.org/6be7/55c971aed4afeb45e600978afcaddeba10b4.pdf#page=10), [Khalé, Theorem 1.1](https://arxiv.org/pdf/2210.06457#page=1) and the method in [Koukoulopoulos, Section 2](https://arxiv.org/pdf/1405.6592#page=6). The latter paper also provides [the separate minorant in Section 5](https://arxiv.org/pdf/1405.6592#page=17). Source 3 in the catalog is Granville and Soundararajan on unsieved integers, included as background. It is not a distribution theorem for primes in progressions.

The [sieve argument](papers/support-05.pdf) is [PC-MPRS-01-226](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-226). The [greedy counting argument](papers/related-222.pdf) is [PC-MPRS-01-222](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-222). See [Erdős, p. 8](https://www.renyi.hu/~p_erdos/1961-10.pdf#page=8) and [Agrawal, Lemma 4.2](https://arxiv.org/pdf/2611.06798#page=10), especially the [sieve conditions in its proof](https://arxiv.org/pdf/2611.06798#page=13). The [MIT copy](https://dspace.mit.edu/handle/1721.1/131478) supplies Remark 2.5 for the transfer at 0.525.

### Inputs and verification limits

The [primitive Dirichlet zero theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L166-L185) in OpenAI’s solution covers all conductors, including conductor one. The exclusion of nonpositive integers leaves the open critical strip intact. See [Andrew Sutherland’s report on the external checks](https://math.mit.edu/~drew/erh/). No local replay of the external development is claimed.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-226](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-226) · Bounded runs of consecutive Golomb primes · Related study
- [PC-MPRS-01-229](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-229) · Consecutive primes with a sparse set of forbidden factors · Related study
