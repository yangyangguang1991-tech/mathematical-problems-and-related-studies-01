# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [T. R. Hagedorn. Zeros of a real linear recurrence of degree n ≥ 4. Mathematical Reports (2005), 41–47](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/)
2. [F. Amoroso and E. Viada. On the zeros of linear recurrence sequences. Acta Arithmetica 147 (2011) · PDF p. 3](https://www.impan.pl/shop/publication/transaction/download/product/83761#page=3)
3. [R. Fröberg and B. Shapiro. On Vandermonde varieties. Mathematica Scandinavica 119 (2016), 73–91. Problem 7 · PDF p. 18](https://journals.msp.org/mscand/article/download/348/347/379#page=18)

## Use of prior work

### Recurrence papers

The analytic argument uses Theorem A and the exponential lemma of the real-root paper. The fourth-order paper gives the degree estimates and the separate symmetry paper treats the possible exceptions for two double roots. The latter conclusions have different hypotheses from the triple-root case.

- [PC-MPRS-01-098](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-098) · A five-term complex exponential sum with seven simple real zeros · [Local paper](papers/related-098.pdf)
- [PC-MPRS-01-099](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-099) · A parity criterion for four-point interpolation at real root ratios · [Local paper](papers/support-01.pdf)
- [PC-MPRS-01-104](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-104) · Central symmetry of five integer zeros for two real double roots · [Local paper](papers/support-03.pdf)

### Links to supporting entries

- [PC-MPRS-01-097](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-097) · Reflection factors and real zeros of five-term exponential sums
- [PC-MPRS-01-123](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-123) · Real roots and total multiplicity on a fixed lattice support

### Scope of the real-root comparison

The [journal abstract of Hagedorn](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) assumes simple nondegenerate real roots. [Rajaei, Theorem 10](https://arxiv.org/pdf/2612.23443#page=10) explicitly states attainment of the bound 2d-3 for every degree d at least two under those assumptions. The repeated-root case requires a separate argument. [Amoroso and Viada, Theorem 1.2](https://www.impan.pl/shop/publication/transaction/download/product/83761#page=3) allows repeated roots in a general nondegenerate bound. The full text of Hagedorn has yet to be compared.

### Counting and sequence formulas

[O'Sullivan and Busch, equation (10b)](https://arxiv.org/pdf/0810.0231#page=3) gives the state count used for [A144678](https://oeis.org/A144678) with anisotropy parameter four. The gap classification yields a bijection to these states. [A240847](https://oeis.org/A240847) is Paul Curtz's entry. G. C. Greubel gives its Fibonacci and Lucas formula. [A102841](https://oeis.org/A102841) is by Creighton Dement, corrected by T. D. Noe. [A232601](https://oeis.org/A232601) and [A232603](https://oeis.org/A232603) are due to Stanislav Sykora. The extensions to negative indices use the minimal bilateral recurrences.

### Effective bounds and the unrestricted arguments

[Lenstra, Propositions 2.2 and 2.3](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1999a/art.pdf#page=4) states the height lower bound and a gap criterion. The manuscript derives its own coefficient estimate by the product formula. [Smyth, formula (15)](https://arxiv.org/pdf/math/0701397#page=7) gives the nonreciprocal bound. The finite span estimates are separate from the exclusion proofs. The quadratic argument of [PC-MPRS-01-100](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-100) appears in the appendix of the interpolation paper. The symmetry proof of [PC-MPRS-01-104](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-104) is also included.

### Real recurrences and algebraic degree

The bound allowing repeated roots is in [Dreibelbis, Lemma 2.2.5](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=28430&itemId=12412#page=22). See the [Hagedorn abstract](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) for simple roots and [Rajaei, Theorem 10](https://arxiv.org/pdf/2612.23443#page=10) for sharpness. The full Hagedorn paper was unavailable for comparison.

The bounded-degree calculation uses [the symmetry theorem](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-104), [Dimitrov's house bound](https://annals.math.princeton.edu/articles/22975) for the general cutoff and [Smyth, inequality (15)](https://arxiv.org/pdf/math/0701397#page=7) for nonreciprocal algebraic integers. See [Smyth's article](https://doi.org/10.1112/blms/3.2.169) and [the earlier classification for totally real ratios](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-099).

### Real zero bounds and orbit intersections

For repeated roots see [J. D. Dreibelbis, Lemma 2.2.5](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=28430&itemId=12412#page=22). The last application concerns [Conjectures 5.0.2 and 5.0.3](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=28430&itemId=12412#page=64). The support convention is specified immediately before the latter. A [subsequent conference abstract](https://people.math.rochester.edu/faculty/ttucker/Upstate2012.dir/Abs.dir/Abstracts.pdf#page=1) announces a uniform bound without giving its formula. We do not infer priority from that abstract. For simple roots compare [Hagedorn's abstract](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) and [Rajaei, Theorem 10](https://arxiv.org/pdf/2612.23443#page=10). The full Hagedorn article was unavailable for comparison.

The sparse count uses [Binyamini, Novikov and Zak](https://annals.math.princeton.edu/2024/199-2/p05). See [Theorem 2 of the preprint](https://arxiv.org/pdf/2202.05305#page=2) for the formulation with blocks. The author's surname appears as Zack in that version.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-099](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-099) · A parity criterion for four-point interpolation at real root ratios · Related study
- [PC-MPRS-01-100](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-100) · A sharp four-point bound for a triple root and a simple root · Related study
- [PC-MPRS-01-103](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-103) · Bilateral zeros in three examples with a triple root · Related study
- [PC-MPRS-01-104](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-104) · Central symmetry of five integer zeros for two real double roots · Related study
- [PC-MPRS-01-105](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-105) · Completing exact four-point sets and the least counting period · Related study
- [PC-MPRS-01-109](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-109) · Effective finiteness of exceptional five-point configurations · Related study
- [PC-MPRS-01-112](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-112) · Five-point zero sets and the quantum states counted by A144678 · Related study
- [PC-MPRS-01-116](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-116) · Integer zero sets of rational recurrences of order four · Related study
- [PC-MPRS-01-118](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-118) · Order-four recurrences with totally real algebraic root ratios · Related study
- [PC-MPRS-01-119](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-119) · Ordering modulus ratios and counting double solutions at four points · Related study
- [PC-MPRS-01-127](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-127) · Seven zeros in the bilateral difference table of A240847 · Related study
- [PC-MPRS-01-128](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-128) · Symmetry for two real double roots with a nonunit modulus ratio · Related study
- [PC-MPRS-01-133](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-133) · When do finitely many zeros force additional integer zeros? · Related study
- [PC-MPRS-01-126](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-126) · Reflection pairs with repeated roots beyond the parameter count
- [PC-MPRS-01-101](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-101) · An order-four counterexample to Problem 5 of Fröberg and Shapiro
- [PC-MPRS-01-107](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-107) · Counting integer zero sets of recurrences with real roots
- [PC-MPRS-01-108](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-108) · Differences of consecutive gaps among five integer zeros
- [PC-MPRS-01-113](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-113) · Height of the modulus ratio and conjugates on the unit circle
- [PC-MPRS-01-114](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-114) · Independence of analytic root times for two exponential polynomials
- [PC-MPRS-01-120](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-120) · Parity and positions of zeros with repeated characteristic roots
- [PC-MPRS-01-121](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-121) · Parity counts of zeros for simple real characteristic roots
- [PC-MPRS-01-122](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-122) · Primitive span of asymmetric patterns for two double roots
- [PC-MPRS-01-129](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-129) · Two segments of integer zeros with equal step
- [PC-MPRS-01-134](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-134) · When do finitely many zeros force an infinite progression?

## Archived copies

- [Abstracts of the Second Annual Upstate Number Theory Conference](https://web.archive.org/web/20240708003809id_/https://people.math.rochester.edu/faculty/ttucker/Upstate2012.dir/Abs.dir/Abstracts.pdf)
- [H. W. Lenstra, Jr., Finding small degree factors of lacunary polynomials](https://web.archive.org/web/20260303181517id_/https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1999a/art.pdf)
