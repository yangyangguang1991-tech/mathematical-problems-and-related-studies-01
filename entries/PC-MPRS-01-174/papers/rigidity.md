# Appendix A. Preserving a count gap

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-174](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-174) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Fix $L\ge4$, $2\le m<L$, $\gcd(m,L)=1$, and $k\in\{1,2\}$. For every nonzero residue $i$ let $r_i\equiv-mi\pmod L$ and put $P=\{r_1,\ldots,r_{L-1}\}$. Set $a=m^k$. For every integer $D$ and every sufficiently large length we prove that the steps

$$
   i,j\ne0\bmod L,\qquad j=ai+D\bmod L,\qquad
            D'=(mD+r_j-ar_i)/L
$$

can end at an integer nonzero modulo $L$.

## A1. Two possible breaks
Write $N=L^2$ and $U=\{r_i\bmod N:i\ne0\bmod L\}$. This set has one lift of each nonzero class modulo $L$. Call a residue $h$ degenerate if for $D\equiv h\bmod L$ the difference $r_j-ar_i$ has just one value $A$ modulo $N$. Equivalently $f(x)=ax+A$, with $A\equiv-mh\bmod L$, sends each point of $U$ back into $U$ whenever its image is nonzero modulo $L$. For two degenerate classes write $f$ and $f_+=f+t$ with $L\nmid t$. Then

$$
      z\in U,\quad z\not\equiv A,-t\bmod L\quad\Longrightarrow\quad z+t\in U .
$$

Indeed take the unique nonzero preimage class modulo $L$ under $f$, use its lift, and apply $f_+$. Put $e=\gcd(t,L)$. The period modulo $L$ is $L/e$ and that modulo $N$ is at least $(L/e)^2$ since $\gcd(t,N)\mid e^2$. No complete cycle fits in $U$. Every class modulo $e$ occurs and must have a break, so $e\le2$.

With at most one degenerate class we can remain outside it, then avoid zero on the last step, because each nondegenerate class has two or more successor residues. If initially in the degenerate class, first leave it whenever possible. If all reachable states stay in one nonzero class we are done. If all stay at residue zero, two different states could repeatedly take the same lower index, multiplying their difference by $m/L$ each time, impossible for a nonzero integer difference. A single state would force $r_{ai}-ar_i$ constant as an integer, impossible because the diameter of $P$ is positive and $i\mapsto ai$ permutes the indices. It remains to analyze two degenerate classes.

## A2. Excluding a unit difference
Suppose $e=1$ and $L\ge6$. Multiply the points and constant terms by $t^{-1}\bmod N$. We now have $t=1$. Swapping the maps and normalizing again changes $b=A\bmod L$ to $L-1-b$, so take $b\ge(L-1)/2$ in least nonnegative representatives. The breaks imply that $U$ consists of

$$
          P_1=[1,b]+u,\qquad P_2=[b+1,L-1]+v,\qquad L\mid u,v ,
$$

with integer intervals modulo $N$. The image under $f$ fills $(P_1-1)\cup P_2$. Indeed its residues avoid $b$, every nonzero image belongs to $U$, and the zero residue is forced by $f_+$ whenever it occurs.

**Small slopes**
If $2\le a<L$, some adjacent pair in the first segment crosses a multiple of $L$ in $ai+b$. If $a+b<L$, use $(a+1)b\ge L$. Otherwise $(a+1)b\ge2L$, since the contrary gives $(a-1)b<2(L-b)\le2a$, impossible for $a\ge3,b\ge3$ or $a=2,b\ge L-2$. If the crossing lands on zero use $f_+$, crossing from $L-a+1$ to one. The two nonzero images differ by $a$ modulo $N$ but by $a-L$ in least residues modulo $L$. They must pass from the second segment to the first and $v=u-L\bmod N$. An empty second segment already gives a contradiction.

We also need slope $-2$. For odd $b$ use $b-2i$ from one to minus one. For even $b$ use $f_+$ at the pair where $f$ goes from zero to minus two. The same congruence $v=u-L$ follows. Thus in all these cases $U$ fits in an interval of span $L-1$. Delete at most one point whose image under $f$ is zero modulo $L$. The remaining extremes have distance $L-3\le w\le L-1$. Their images cannot both fit, since $L-1<|a|w<N-(L-1)$.

**Large slopes**
Now $a=m^2\ge L$ has distance at least $L-1$ from $N\mathbb Z$. Within each input segment adjacent images must therefore alternate between the two target segments. The segment lengths differ by at most two, so $b-1\le(L-1)/2$. The first and third points of the first segment have images in the same target segment, giving $2a=N+j$, $|j|\le b-1$. The alternatives near zero and $2N$ are excluded by $L\le a\le(L-1)^2$.

Write $r=a\bmod L$. Color the cycle $ai+b\bmod L$ according to membership in $[0,b-1]$. The within-segment transitions give $L-3$ switches. In the full cycle there are at most $2\min(r,L-r)$ switches by counting crossings of the two boundary cuts in the shorter direction. Thus $|2r-L|\le3$. Since $j\equiv2r\bmod L$ and $|j|<L/2$, we have $|j|\le3$. Coprimality excludes zero. For $|j|=3$, reduction of $2m^2=L^2+j$ modulo three forces both $m,L$ divisible by three. For $|j|=2$ the modulus $L$ is even and reduction modulo $2L$ gives $r\equiv\pm1\bmod L$, contradicting the switch bound. For $|j|=1$ take the inverse affine maps. Each inverse preserves $U$ whenever its output is nonzero modulo $L$, by taking the lift of that output class and applying the original map. Their translation difference is a unit and their slope is $\pm2\bmod N$, already excluded.

**Small moduli**
For $L=4,5$ translate all nonzero remainders by a common multiple of $L$ to make $r_1=L-m$, preserving degeneracy. For each coprime $2\le m<L$ take all $L^{L-2}$ choices $r_i=(-mi\bmod L)+Lt_i$, $0\le t_i<L$ for $2\le i<L$. For each $k=1,2$ and each $h$ collect the values $r_{ai+h}-ar_i\bmod N$ with $i,ai+h$ nonzero modulo $L$. Among the singleton classes no two differ by a unit. This finite step uses 391 tables at two levels and is reproduced in `checks.py`.

## A3. The exceptional arrangement
If $e=2$ put $L=2s$. Then $A$ is odd since otherwise the odd cycle has no break. The segments consist of

$$
       O+it\quad(0\le i<s),\qquad E+it\quad(1\le i<s),
       \qquad O\equiv A+t,\quad E\equiv0\bmod L .
$$

The odd inputs under $f$ fill $E+it$ for $0\le i<s$, using $f_+$ for residue zero. The even inputs fill $O+it$ for $0\le i<s-1$, omitting residue $A$.

Let $T=N/\gcd(t,N)\ge s^2$. Consecutive odd inputs have target indices differing by $a\bmod T$, of absolute value at most $s-1<T/2$. The difference is constant and equals $1$ or $-1$ since the target is filled. Both segments have the same orientation. In reverse order $f(O)=E+(s-1)t$ and $f(E+t)=O+(s-2)t$, implying $(a+1)(O-E)=0\bmod N$ since $at=-t\bmod N$. For $a=m^2$ this is impossible modulo four. For $a=m$ both signs are impossible since $2\le m\le2s-1$, $T\ge s^2$ and $T=8$ when $s=2$.

Hence $a=m^2\equiv1\bmod T$. Here $\gcd(t,N)$ is two or four, so $s^2\mid T$. We have $0<a-1<4s^2$. If $s$ is even then $T=2s^2$. If $s$ is odd then $a-1$ is even. Thus $a=1+2s^2=1+N/2$ and $8\mid a-1$ forces $s$ even. The forward order gives $f(O)=E$, $f(E+t)=O$, hence $t=(a+1)(O-E)\bmod N$. This forces $O-E$ a unit modulo $L$ since it is odd and $\gcd(t,L)=2$.

Write $\lambda=(O-E)^{-1}\bmod N$ and transform $z$ to $\lambda(z-E)$. The step is now $2+N/2$ and the two origins are one and zero. The unique lift of $x$ is therefore

$$
             z_x=x+\lfloor x/2\rfloor N/2\bmod N,\qquad 1\le x<L.
$$

Put $b=-\lambda mD\bmod L$. The allowed indices correspond to $x\ne0$ and $x+b\ne0\bmod L$. Up to a common constant, $\lambda(r_j-ar_i)$ is

$$
 z_{x+b\bmod L}-az_x\equiv b-L\lfloor(x+b)/L\rfloor+\epsilon_x N/2\bmod N
$$

for an integer $\epsilon_x$. If $2\le b\le L-2$, both quotients occur. The corresponding successor differences are odd because $s$ is even and $\lambda$ odd. At $b=0$ the two parities give successor difference $s\bmod L$. Thus the only possible degenerate classes are $b=1,L-1$, both odd. Their difference in $D$ has gcd two with $L$.

For $s\ge4$ the exhibited pairs of successors cannot both be degenerate, since neither an odd difference nor $s$ has that gcd. Stay nondegenerate and avoid zero at the last step. When $s=2$, $L=4,m=3,k=2$. From $b=2$ an even successor is possible. From $b=0$, if no even successor exists, take the points $x=1,3$. Both have $j=i$ and the two successors differ by $(1-9)(r_i-r_{i'})/4\equiv4\bmod8$. They agree modulo four. Append the same valid index to both. The new difference is odd, so either parity is available after two steps. For any positive length starting at an even state, finish in one step by avoiding zero, or move to an even state in one or two steps and apply induction. If exactly two steps remain and the two-step maneuver is needed, take its odd endpoint. Finally, from a degenerate start first reach a nondegenerate state if possible. Otherwise every reached state is already nonzero modulo $L$. This proves the lemma.
