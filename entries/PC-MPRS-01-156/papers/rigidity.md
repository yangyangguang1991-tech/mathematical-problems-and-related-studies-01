# Endpoints after steps preserving a count difference of one

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-156](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-156) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

[Entry](../README.md) | [Proof of the block criteria](manuscript.pdf) | [Reproduction](../REPRODUCE.md)

Assume $L\ge4$, $2\le m\le2L-3$ and $\gcd(m,L)=1$. The integers $r_i\equiv-mi\pmod L$ for $1\le i<L$ can have either sign. If the current two values satisfy $y=mx+D$, choosing a nonzero residue $i$ of $x$ with $j=mi+D\not\equiv0\pmod L$ gives the transition

$$
D'=(mD+r_j-mr_i)/L.
$$

Subscripts are taken modulo $L$. Call $h$ exceptional when $r_{mi+h}-mr_i$ is constant modulo $L^2$ over all allowed $i$. At least $L-2$ choices have both indices nonzero.

**Lemma.** At most one residue $h$ is exceptional. From any fixed integer $D$, for every sufficiently large $n$ there is a path of exactly $n$ transitions ending at a value not divisible by $L$.

## Two affine maps

Let $U$ be the set of nonzero branch constants in $\mathbb Z/L^2\mathbb Z$. There is one element above each nonzero residue modulo $L$, and none above zero. An exceptional residue gives a map $f(z)=mz+A$, with $A\equiv-mh\pmod L$, such that $f(z)\in U$ whenever $z\in U$ and $f(z)$ is nonzero modulo $L$.

Suppose two such maps exist, the second equal to $f+t$ with $L\nmid t$. For every $z\in U$ with $z\not\equiv A,-t\pmod L$, we have $z+t\in U$. Indeed $f$ has a preimage of $z$ modulo $L$ in a nonzero class. Its representative in $U$ maps to $z$ by uniqueness, and the second map gives $z+t$.

Put $e=\gcd(t,L)$. Addition by $t$ has order $L/e$ modulo $L$ and order $T=L^2/\gcd(t,L^2)\ge(L/e)^2$ modulo $L^2$. A full cycle of length $L/e$ in $U$ is therefore impossible. Each nonzero class modulo $e$ would give a full cycle unless it contains $A$, as the class of $-t$ modulo $e$ is zero. Thus $e\le2$.

## A unit step

For $e=1$ scale by $t^{-1}$ and use $t=1$. By swapping the two maps and negating, we may take $b=A\bmod L$ in $[(L-1)/2,L-1]$. The two runs in $U$ are

$$
[1,b]+u,\qquad [b+1,L-1]+v,\qquad L\mid u,v,
$$

where intervals are integral and the second one can be empty. Indeed consecutive elements are forced except at the cuts above. Since $f(U)$ avoids the class $b$ and is contained in $U\cup(U-1)$, its two runs are exactly $[0,b-1]+u$ and $[b+1,L-1]+v$. The cardinalities sum to $L-1$ and $f$ is injective.

Assume first $L\ge6$ and $m<L$. Among the consecutive $i$ in $[1,b]$ there is a step where $mi+b$ crosses a multiple of $L$, counting equality at the right endpoint only. If $m+b<L$, use $(m+1)b\ge L$. Otherwise $m+b<2L$ and $(m+1)b\ge2L$, since failure would give $(m-1)b<2(L-b)\le2m$, impossible for $m\ge3,b\ge3$ or $m=2,b\ge4$.

Use $f$ on this pair of source points, or use $f+1$ if the right residue would be zero. Both image residues are nonzero and decrease by $L-m$. The image points in $U$ differ by $m$ modulo $L^2$, so they belong to different runs. The left point is in the second run and the right point in the first. This forces $v=u-L$ modulo $L^2$. Now $U$ has integer representatives of span $L-1$. Remove the possible single input whose image under $f$ is zero modulo $L$. The extreme remaining points are at distance $w$ with $L-3\le w\le L-1$. But $L-1<mw<L^2-(L-1)$ makes their two images in $U$ impossible.

For $L\ge6$ and $L<m\le2L-3$, take the first three points in the first source run. Adjacent images under $f$ differ by $m$ modulo $L^2$, too far apart to lie in the same target run. Thus the first and third have to be in one run. Their difference $2m$ lies strictly between $L-1$ and $L^2-(L-1)$, again impossible.

## A step of gcd two

Here $L=2s$, and $A$ must be odd to break the cycle of odd residues. In step $t$ the odd representatives run from the class $A+t$ to the class $A$, a run of length $s$. The even representatives run from $t$ to $-t$, a run of length $s-1$. The images under $f$ of the odd run lie in the even run or its translate by $-t$, hence in one run of length $s$.

Number these $s$ target positions from zero. The successive position differences are congruent to $m$ modulo $T$ and have magnitude at most $s-1<T/2$. All are therefore equal. Injectivity and the span of the target force this common integer to be $1$ or $-1$. For $s\ge4$ we have $m\le4s-3<s^2-1\le T-1$. For $s=3$ coprimality and $m\le9$ give $m\le7<T-1$, and for $s=2$ we have $T=8$ and $m\le5$. None allows $m\equiv\pm1\pmod T$.

## Small moduli

For $L=4,5$ we use the following exhaustive check. Adding the same multiple of $L$ to every nonzero branch constant changes each tested expression by the same constant. We can therefore fix $r_1=(-m)\bmod L$. The other $L-2$ constants each have $L$ lifts. This gives 657 tables across the seven coprime parameter pairs. The code also checks the maximum observed count.

~~~python
from itertools import product
from math import gcd

def small():
    for L in (4,5):
        for m in range(2,2*L-2):
            if gcd(m,L)>1:
                continue
            count=largest=0
            for q in product(range(L),repeat=L-2):
                r=[0,(-m)%L]+[(-m*i)%L+L*b for i,b in enumerate(q,2)]
                bad=[h for h in range(L) if len({
                    (r[(m*i+h)%L]-m*r[i])%(L*L)
                    for i in range(1,L) if (m*i+h)%L})==1]
                count+=1
                largest=max(largest,len(bad))
            assert count==L**(L-2)
            assert largest==(0 if (L,m) in ((4,3),(5,4)) else 1)
            print(L,m,count,largest)

small()
~~~

## The endpoint

At a nonexceptional residue, at least two next residues are possible. Avoid the exceptional one until the last step and then avoid zero. Starting at the unique exceptional residue, first leave it if possible. If every path stays there and it is nonzero, the claim already holds.

Suppose instead that every reachable $D$ is a multiple of $L$. Append the same nonzero choices to any two such states. After $n$ steps their difference is multiplied by $(m/L)^n$. Integrality for all $n$ and coprimality force the starting difference to be zero. Thus only one integer is reachable. This would force $r_{mi}-mr_i$ to be constant over all nonzero indices. Since multiplication by $m$ permutes those indices, the positive diameter of their constants would equal $m$ times itself. This proves the lemma in the expanding case as well as the contracting case.

The threshold need not be uniform in $D$. For $L=5,m=2$ take $(r_1,r_2,r_3,r_4)=(3,21,9,-3)$. At residue one every allowed numerator correction equals three. Thus $D=1$ stays at one. For $D=1+5^n z$ with $z\equiv-2^{-n}\pmod5$, the first $n$ steps give $D_j=1+2^j5^{n-j}z$ and step $n$ is forced to give zero modulo five.
