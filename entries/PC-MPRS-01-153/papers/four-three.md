# Three nonzero remainders modulo four

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-153](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-153) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This supplement to the paper [Expanding branches and sparse witnesses for counted coalescence](support-01.pdf) uses its counted merger convention. An offset is admissible if it is a multiple of $d$ below. The branches of the map are $x/4$ at residue zero and $(3x+r_j)/4$ at the other residues. A counted merger means equality of the two paths at a common time with equal counts of nonzero branches. A finite word of length $k$ prescribes one input class modulo $4^k$. Changing the input by $4^k z$ changes the endpoint by $3^q z$ when the count is $q$. This allows the unused tail to realize any required next residue.

Take $L=4,m=3$, $P=a+g S$ with $S=\{0,p,w\}$, $0<p<w$, $\gcd(p,w)=1$, $g>0$ odd. Require that $P$ represents the three nonzero classes modulo four, assigned by $r_j\equiv j\bmod4$, and that $S$ is complete modulo three. Write $g=Gu$ where $u=3^{\nu_3(g)}$, $d=\gcd(G,a)$ and $A=a/g$.

**Quaternary theorem**

For $w\le 80$ every admissible offset admits a counted merger. At any width the same conclusion holds for a given admissible offset if at some positive count gap $s$ with $K=3^s\ge81$ the construction below reaches

$$
n_0(K)=\lfloor((K-4)w-1)/4\rfloor
$$

consecutive points on one grid. Section Q3 supplies a finite sufficient test at the three lower levels.

## Q1. Restoring an interval at high levels

For current endpoints $y=Kx+D$ set $W=-(D+(K-1)a)/g$, $Y=gW$. Fixing $Y\bmod g$ defines a grid with spacing one in $W$. Use $i,j\in S$ for the nonzero branch remainders $a+gi,a+gj$. The rows $T,U,V,Z$ mean respectively two nonzero branches, only the lower branch zero, only the upper branch zero and both zero. By substitution the corresponding $4W'$ are

$$
3W+Ki-j,\qquad 3W-9KA-j,\qquad W+3A+(K/3)i,\qquad W-3(K-1)A .
$$

The gap stays fixed, increases, decreases or stays fixed respectively. Use $V$ only for $s>0$. The integrality of $gW'$ is necessary and sufficient by reduction modulo four, and the free-tail argument permits extending any realizing prefix. Throughout $d\mid Y$ since $d\mid a,g$.

Put $\Delta=\max(p,w-p)$ and $e=w-2$. From $n=h-l+1$ consecutive points $l,\ldots,h$ the values $3W-j$ fill $[3l-2,3h+2-w]$ on the grid $3l+\mathbb Z$. Indeed for any such point choose $j$ by completeness modulo three, then adding $j$ and dividing by three gives an input grid point strictly between $l-1,h+1$. There are $\max(0,3n-e)$ numerator points. Integrality selects one in four, so $U$ gives at least $\lfloor(3n-e)/4\rfloor$ points. If

$$
n\ge Q(K)=\lceil(K\Delta+e)/3\rceil ,
$$

the translates by $Ki$ join and $T$ gives at least $\lfloor(3n-e+Kw)/4\rfloor$ points. Its endpoints satisfy

$$
l'\le(3l+1)/4,\qquad h'\ge(3h+(K-1)w-1)/4 .
$$

For $K\ge3$ one has $Q(K)\le n_*=(K-1)w-1$. The length bound increases strictly below $n_*$ and preserves $n\ge n_*$ thereafter. Since the comparison recursions converge to $1,n_*$ and endpoints lie in $g^{-1}\mathbb Z$, every sufficiently long run covers the grid between $1$ and $n_*$.

**Recovery from a shorter interval**

For $K\ge81$ start with $n=n_0(K)\ge18w$ and take lower digits only from $\{0,w\}$. For fixed $i$ each step gives at least $\lfloor(3n-e)/4\rfloor$ points with

$$
l'\le(3l+Ki+1)/4,\qquad h'\ge(3h+Ki-w-1)/4.
$$

All three successive images are nonempty. After three steps the shifts include $vKw/64$ for $v=9,12,16,21,25,28$, from subset sums of $9,12,16$. All output grids agree. Extend the guaranteed endpoints by one on each side and take open intervals. Their length is

$$
(27(n+1)-37w)/64>5Kw/64
$$

using $n+1\ge(K-4)w/4$ and $7K>256$. The shifts differ successively by at most $5Kw/64$. Their intervals therefore cover a single interval longer than $24Kw/64$. This gives at least $\lfloor3Kw/8\rfloor\ge Q(K)$ points, so restoration follows.

From a restored segment, $U$ gives at least $n_0(3K)$ points. The row $Z$ gives at least $\lfloor n_*/4\rfloor\ge n_0(K)$. After $U$ and restoration at $3K$, $V$ with $i=0$ gives at least $\lfloor((3K-1)w-1)/4\rfloor\ge n_0(K)$. Thus any higher level is accessible. After $Z$ restore using a number of steps $T$ congruent to one modulo the order of $3/4$ modulo $G$. Alternatively take $U$, restore, take $V$ with $i=0$ and restore, both restoration lengths multiples of the order. The actions modulo $G$ are

$$
(3Y-9(K-1)a)/16,\qquad (3Y+(12-9K)a)/16.
$$

Composing the second with the inverse of the first gives translation by $3a/16$, generating the multiples of $d$ modulo $G$. Positive powers realize inverses, and sufficiently many steps $T$ clear the component modulo $u$. Hence every grid with $d\mid Y,\ u\mid Y$ is covered in $0<W<(K-1)w$ at every sufficiently high level. Here a grid point outside $[1,n_*]$ but in the open interval is covered because the actual reachable endpoints satisfy $l\le1$ and $h\ge n_*$ on that grid.

## Q2. Exact endpoints for arbitrary widths

At any level $s\ge0$, $K=3^s$, the following targets are reachable for each $b\ge0$.

$$
A<W<A+Kw,\qquad d\mid Y,\qquad a+4^b(Y-a)\equiv0\bmod u .      \tag{Q1}
$$

Choose an arbitrarily large number of descents congruent to $b$ modulo the order of four modulo $u$ and reverse them. Write $W_h=A+K3^h z_h$ starting with $z_0=(W-A)/K$. Choose $i\in S$ at each step with $z_{h+1}=(4z_h-i)/3\in[\eta,w-\eta]$. For small fixed $\eta>0$ the initial point belongs to this interval and $3(w-2\eta)>\Delta$, so the intervals $i+3[\eta,w-\eta]$ cover $4[\eta,w-\eta]$. The recurrence $Y_{h+1}=4Y_h-3a-K3^h gi$ preserves integrality and gives $Y_{h+1}-a\equiv4(Y_h-a)\bmod g$. The high target is therefore available by Section Q1.

If $-w<A<0$, take $W=0$ at a tie in (Q1). If $A<-w$ reflect both paths and remainders, sending $A$ to $-w-A$ and $W$ to $(K-1)w-W$. The endpoints $A=0,-w$ violate the branch congruences. Assume $A>0$ and put $v=\gcd(u,a)$, $r=u/v$. From $W_0=A+x$ orient the difference as $a+gx$. Using $U,V$ with digits $i,j$ gives

$$
D_2/g=(3x+i-4j)/16 .
$$

Integrality of $D_2$ suffices since the intermediate difference is $4D_2+a+gj$.

For $r=1$ take $x=i=j=p$. For $r=3^\nu$ with $\nu\ge2$, put $\alpha=\min(p,w-p)$. Start at $d_0=0$ and take $\nu-1$ reverse steps

$$
d_{k+1}=(4d_k-\delta_k)/3,\qquad
                         \delta_k\in\{0,\pm\alpha\}\subset S-S .
$$

Choose either nonzero sign first, then the nearest digit to $4d_k$. This keeps $|d_k|\le\alpha/3$. Each $3^kd_k$ for $k\ge1$ is integral and nonzero modulo three, since $3\nmid\alpha$. For $D_*=d_{\nu-1}$ choose $i=j=0$ if positive and $i=j=w$ if negative. Set $x=i+16D_*/3$. Then $0<x<w$ since $16\alpha/9\le8w/9$. By the first sign make $3^\nu x\equiv-(a/v)G^{-1}\bmod3$. Powers of four cover all units congruent to one modulo three, by $\nu_3(4^{3^j}-1)=j+1$. Thus some $b$ gives $u\mid a+4^b gx$ in (Q1), and $d\mid gx$. The two steps give $D_2=gD_*$, and the reverse construction supplies forward $T$ steps to zero. All $gd_k$ are integers.

**The case $r=3$**

Choose $i\in S$ with $i\equiv(a/v)G^{-1}\bmod3$. Put $d_0=i/3\in(0,w/3]$, so $u\mid g(A-d_0)$. The target $W_0=A-d_0$ finishes with $x=-d_0$ and $j=0$. The equality $A=d_0$ is impossible since $a+gi=4a$ would represent zero modulo four.

For each grid with $u,d$ dividing $Y$, apply $k=1,2$ steps $T$ after (Q1) with $b=0$, choosing the initial grid modulo $G$ by inverting the multiplier. The endpoint bounds give coverage in

$$
\rho^k A<W<\rho^k A+(K-1+\rho^k)w,\qquad \rho=3/4 .
$$

Initially there are at least $Kw-1$ points. Even for $K=1$ the first step gives at least $\lfloor(3w-1)/4\rfloor$ points, enough for $3n-e\ge\Delta$ since $\Delta\le w-1$ (check $w=2,3$ directly). Reverse $s$ descents. The shifts from digits $0,w$ are subset sums of $w4^{s-h}3^{h-1}$ for $1\le h\le s$. They span $0$ through $(4^s-K)w$ with gap at most $Kw/3$ when $s\ge1$. Indeed the ascending weights have ratio $4/3$ and each is at most the preceding sum plus the first. The open intervals are longer than this gap. For $s=0$ no shifts are needed. As $u\mid3a$, the inverse steps preserve the required divisibility. We obtain

$$
\lambda_0 A<W_0<\lambda_0(A+w),\qquad
                   \lambda_0=1-(1-\rho^k)/4^s,\qquad u,d\mid gW_0 .
$$

For $W_0=A-d_0$ the range with $F_k=1-\rho^k$ becomes

$$
4^s d_0/F_k<A<4^s(w+d_0)/F_k-w.
$$

The overlaps from $k=2$ to one at fixed $s$, then to $k=2$ at $s+1$, have lengths $4^s(16w-12d_0)/7-w$ and $4^s(28w-36d_0)/7-w$, both positive. Thus $A>16d_0/7$ is covered. For $A\le16d_0/7\le16w/21$ the three intervals with $s=0,k=0,1,2$ join to give $(9A/16,A+w)$, using (Q1) for $k=0$. The ratio of endpoints exceeds four since $A<4w/5$. The initial $|A-d_0|$ is nonzero and below $A+w$, so some $4^j|A-d_0|$ lies inside. Its grid meets the divisibility conditions. Use $j$ steps $Z$ and orient as needed.

## Q3. A finite starting test

For a nonzero admissible difference remove factors of four by $Z$ and take $U$ to reach $K=3$. Test $K=3,9,27$. Start from $\{0,\ldots,n-1\}$ with $n=1$ at $K=3$ and $n=n_0(K)$ otherwise. For each remaining shape $X$ and each $\beta=0,1,2,3$ form

$$
\{(3x+Ki+\beta-j)/4:x\in X,\ i,j\in S\}\cap\mathbb Z.
$$

Discard shapes containing $Q(K)$ consecutive points. Otherwise subtract the minimum and deduplicate. The input and output grid origins $l,\theta'$ satisfy $3l-4\theta'\in\mathbb Z$, so these phases include all true transitions up to translation. If every branch stops we can restore at that level and use $U$ to obtain the next seed. This takes us to $K=81$.

The program `seed4b.py` checks $2\le w\le80$ and $1\le p\le w/2$ with $\gcd(p,w)=1$ and three distinct residues modulo both three and four. Reflection covers $p>w/2$, since reflecting a shape and replacing $S$ by $w-S$ reflect the output up to translation and permute the phases. There are 121 cases. Maximum depths at $K=3,9,27$ are $14,5,3$. The code uses one byte per point, expands the indices by three and takes the union of translates by $Ki+(w-j)$. Reading every fourth byte for each starting position and dropping exterior zeros implements the four phases. A direct enumeration with integer tuples in `cold4.py` agrees through width 20. These finite checks and the preceding argument prove the quaternary theorem.
