# Simultaneous additive and multiplicative dominance in fields of small characteristic

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-001](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-001) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Let $F$ be any field and let $A$ be a finite subset of $F^\times$. Both inputs in each sum, difference, product and quotient may coincide. The table describes existence for both finite and infinite $F$. The assertion about containing a finite field means containing a subfield of that cardinality.

| Characteristic | An eight-element set exists exactly when | A nine-element set exists exactly when |
|---:|---|---|
| 2 | Never | Never |
| 3 | $F$ contains $\mathbb F_{81}$ | $F$ contains $\mathbb F_{27}$ or $\mathbb F_{81}$ |
| 5 | Never | $F$ contains $\mathbb F_{25}$ |
| 7 or 11 | Never | Never |

For finite $F=\mathbb F_{p^n}$, subfield containment $\mathbb F_{p^e}\subseteq F$ is equivalent to $e\mid n$. The companion report covers characteristic zero and primes $p\ge13$. Together, the eight-element cases are exactly characteristic 3 with $\mathbb F_{81}$, and characteristic 23. The nine-element cases add characteristic 3 with $\mathbb F_{27}$, characteristic 5 with $\mathbb F_{25}$, and characteristic 29. No field admits a simultaneous set on seven or fewer elements. For size seven this uses Herrmann's single two-parameter family in characteristic seven and its two one-parameter exceptions in characteristics 17 and 19. In the latter cases a nontrivial collision forces a translate in the prime subfield, and each unit translate can be tested directly; in characteristic seven the two-parameter calculation is included below. Herrmann's Theorems 1.1–1.2 exclude sizes five and six. [Herrmann v2, Theorems 1.1–1.5](https://arxiv.org/html/2608.22189v2)

For an elementary check of sizes at most four, assume the characteristic differs from two. A nontrivial equality of sums involving four distinct elements makes the four-set centrally symmetric. Otherwise all sum collisions are midpoint triples $2a=b+c$, each removing exactly one sum and at most two differences. For four elements let $r$ count these midpoint equations. Each element can be a midpoint at most once, since any two pairs of endpoints among the other three elements share a member. Consequently there are $10-r$ sums and at least $13-2r$ differences. Dominance needs $r=4$. In characteristic three any midpoint triple gives three midpoint equations on the same three elements, and no other triple can share two of them, so $r=4$ is impossible. In all other characteristics let $S$ be the sum of the four elements. For every midpoint $a$, its one unused element is $S-3a$. Subtracting $S/4$ from the set shows that multiplication by $-3$ permutes a four-element set of nonzero elements without fixed points. All its orbits have the same size, so the order of $-3$ divides four. The condition $81=1$ forces characteristic five. There $(-3)^2=-1$, giving central symmetry once more. For three elements the analogous bound is six minus $r$ sums against at least seven minus $2r$ differences. Outside characteristic three a triple has at most one midpoint. In characteristic three a midpoint triple is an entire affine copy of $\mathbb F_3$, centrally symmetric. Sets of sizes at most two are centrally symmetric in every field.

## Positive examples

Encode $u_0+u_1 x+\cdots+u_{d-1}x^{d-1}$ as the ordinary integer $\sum u_i p^i$, where $0\le u_i<p$. All arithmetic on the four image sets is in the displayed field. The polynomial relation defines a field in each case. The checker also verifies that $x$ enumerates all nonzero field elements through its powers.

| Field relation | $k$ | Encoded elements | $(\lvert A+A\rvert,\lvert A-A\rvert,\lvert AA\rvert,\lvert A/A\rvert)$ |
|---|---:|---|---|
| $p=3,\ x^3=x+2$ | 9 | 2,6,8,11,13,15,19,25,26 | 26,25,25,24 |
| $p=3,\ x^4=x+1$ | 8 | 9,13,14,15,36,65,67,68 | 26,25,20,19 |
| $p=3,\ x^4=x+1$ | 9 | 9,13,14,15,36,64,65,67,68 | 27,25,20,19 |
| $p=5,\ x^2=x+3$ | 9 | 7,10,11,16,17,18,19,20,22 | 24,23,23,22 |

## Two independent additive parameters

Characteristic two gives $A+A=A-A$. In all other small characteristics take exactly the additive configurations in Herrmann's main theorems. When his parameter list has two linearly independent elements $a,b$, divide by $a$ and write $z=b/a\notin\mathbb F_p$. Every component $s_i$ of the listed template is a linear polynomial in $z$. Each translated model is $t+\{s_i\}$ up to multiplication by a nonzero constant. A nontrivial equality of products at a unit translate has the form

$$
t=\frac{s_ks_l-s_is_j}{s_i+s_j-s_k-s_l}.
$$

A pair of products sharing an index is excluded because all elements are distinct and nonzero. If the denominator is the zero polynomial, no equality is possible, since two equal pair sums and products have identical unordered pairs of roots. Every nonzero linear denominator remains nonzero at an admissible $z$. Thus $t\in\mathbb F_p(z)$. Equality between two candidate shifts is decided by a polynomial of degree at most three, obtained by cross multiplication; the condition that a shifted value is zero has degree at most two. For parameters of degree greater than three, including transcendental parameters, the complete equality pattern is consequently the same as for any single parameter of degree four. Quotient equality is already determined by the corresponding product equality. The search ranges over the degree-two and degree-three parameters up to Frobenius and one exact degree-four parameter. A positive case can stop at a witness. A negative case requires exhaustion.

In characteristic five the lone eight-element family has no success. Four of the five nine-element families have successes in $\mathbb F_{25}$ and none has a success at degree three or a generic parameter. The sole characteristic-seven nine-element family and the sole characteristic-eleven nine-element family have none at any of the three parameter types. The seven-element family in characteristic seven also has none. The eight-element additive classification has no configurations in characteristics seven and eleven. [Herrmann, original parameter lists](https://arxiv.org/html/2608.22189v2#S1)

## Three independent parameters in characteristic three

There is one eight-element template and three nine-element templates over three linearly independent elements $a,b,c$. They give a projective point $P=[a:b:c]=[1:z:w]$ on no $\mathbb F_3$-rational line. Let $s_i$ denote the corresponding homogeneous linear forms. For each formal pair of distinct unordered products use the candidate $r=N/L$ above, with $N$ quadratic and $L$ linear. Discard identically zero denominators, and combine identical rational functions. When $P$ is fixed, a nontrivial collision forces $t/a\in\mathbb F_3(z,w)$ after normalization. Correspondence of candidates $N/L$ and $N'/L'$ is tested by the homogeneous cubic $NL'-N'L$.

For $P$ lying on no rational line, a product of rational linear factors cannot vanish. Every remaining nonzero cubic has at most one admissible irreducible factor over $\mathbb F_3$: a quadratic times a rational line, or the cubic itself. The factor is unique up to a nonzero scalar. Irreducibility used here is over the ground field, so possible conjugate components over an extension are included. In a fixed candidate's list all product coincidences therefore occur identically or have a single associated irreducible conic or cubic equation.

For a fixed candidate the certificate enumerates first the generic equality pattern, then each pattern obtained when exactly one such irreducible equation vanishes. It reconstructs the product and quotient classes directly from the equalities, discarding any shift that makes a coordinate zero. No such pattern is simultaneously dominant in any of the four templates. The enumeration of conic/cubic factors can be done by enumerating just the 13 projective linear forms and all 364 projective quadratic forms, since every reducible cubic over $\mathbb F_3$ has a rational linear factor.

Consequently a simultaneous model must have two coprime conics or cubics passing through $P$. The projective intersection has degree at most nine by Bézout. It is zero-dimensional, so $P$ has a residue field $\mathbb F_{3^d}$ with $d\le9$; inseparability creates no problem over the finite ground field. The assumption on $a,b,c$ implies $d\ge3$. Multiplication by the original scalar $a$ is harmless. This argument also applies to infinite ambient fields. [Bézout over an algebraically closed field](https://people.math.ethz.ch/~kowalski/bezout.pdf)

The search space consists of pairs $z,w\in\mathbb F_{3^d}$ with $1,z,w$ linearly independent. It suffices to take one representative of each Frobenius orbit of $z$ and all possible $w$. The search can stop once a witness is found for the family in question. At degrees $3,4,5,7$ the resulting profiles for existence of sizes $(8,9)$ are respectively $(0,1),(1,1),(0,0),(0,0)$. The eight-element family was also excluded in $\mathbb F_{3^6}$. The nine-element case there is already supplied by its subfield $\mathbb F_{27}$. Since degrees eight and nine have subfields of degrees four and three respectively, this proves the nine-element characterization. Degree eight also supplies the eight-element witness by inclusion. Only degree nine for the eight-element case requires another exclusion.

### The degree-nine exclusion

If a point of degree nine lies on two coprime curves of degrees at most three, both must be cubics. Their intersection is exactly the nine distinct geometric conjugates of this point, each of multiplicity one. In particular, every cubic vanishing there is in the pencil spanned by those two cubics. For example, over the algebraic closure their complete-intersection ideal sheaf has resolution

$$
0\longrightarrow\mathcal O(-6)\longrightarrow\mathcal O(-3)^2
\longrightarrow\mathcal I_Z\longrightarrow0 .
$$

Twist by three and use $H^0(\mathbf P^2,\mathcal O(-3))=H^1(\mathbf P^2,\mathcal O(-3))=0$. It follows that the full space of cubics through $Z$ is two-dimensional. The cubics with $\mathbb F_3$-coefficients in the span are the $\mathbb F_3$-span of the two original forms, since those forms have independent coefficient vectors already over $\mathbb F_3$. [Cohomology of projective space, Stacks Project, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS)

Each such pencil has four projective members, represented by $f,g,f+g,f-g$. All four must be irreducible over $\mathbb F_3$. Otherwise $P$ would lie on a rational line or a conic, which together with a coprime cubic cannot contain a closed point of degree nine. For the eight-element template the independent symbolic certificate considered all pencils generated by two distinct eligible equations attached to a candidate. It uses all four equations, including members not occurring in that candidate's list, and excludes pencils with a reducible member. None of the 2,686,832 tested candidate/pencil pairs gives more products than quotients. This excludes degree nine for size eight.

## Exact programs

`examples.cjs` constructs finite fields as explicit polynomial quotients, verifies its chosen generator by exhaustively traversing all nonzero elements, and evaluates the source additive models. It uses digitwise addition in the polynomial basis and exact discrete logarithms for products. Supply an output filename to save all input counts and witnesses. `--quick` skips the degree-six and degree-seven scans.

`cubic.cjs` enumerates homogeneous cubic coefficient vectors over $\mathbb F_3$. For any actual root neighborhood, all unordered product classes are recovered by the relevant pairs of indices, and all ordered quotient classes by the four possible cross multiplications of each equality. For $k$ elements and $C$ collision edges, counting all product and quotient classes can be omitted when $4C\le(k-1)(k-2)/2$, since no more than four independent quotient identifications arise per edge. Separate numerator tests discard zero-containing translates. The four templates yielded 366, 594, 570 and 472 distinct generic collision candidates, respectively, and the generic and single-curve cases all failed. The degree-nine pencil check is run for the eight-element template. The programs assert the final observed success and failure profiles.
