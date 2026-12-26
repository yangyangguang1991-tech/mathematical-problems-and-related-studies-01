# Counting the parameters in a composite example for A205531

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-014](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-014) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

For odd $N>1$ let $C(N)$ count $0\le y<N$ with Jacobi symbol $(\frac{y^2-4}{N})=-1$ satisfying both congruences

$$
 (X+2)^{N+1}=5+2t
 \quad\text{in }(\mathbb Z/N\mathbb Z)[X]/(X^2-tX+1)
 \quad(t=y,-y).
$$

This is the existence question in the comments of [A205531](https://oeis.org/A205531), with signs as in the PARI program of [A205535](https://oeis.org/A205535/internal). We impose no minimality or extra coprimality condition. Michal Vavak supplied the 296-digit composite integer and one admissible parameter in [Open Math Agents, PR 289158](https://github.com/lefttosolve2/open-math-agents/pull/289158). The single pair already disproves the proposed test for primality. The enumeration is a separate calculation. See also [PC-MPRS-01-026](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-026) for the treatment of prime powers.

## Exact data and result

Concatenate the lines in each block without spaces. The original integers and a factorization are in [witness.json](../support/set-01/witness.json).

**Modulus $N$**

~~~text
10381795378859076481298312373233608244433950891262865313176574831629348036
21720936485975029535434969898844230863663489810679987899842412503445247402
59421502281657915063637516097033768767532986694363341654037977219488523453
17907954019827098500415475506700016485258859584270362008992455532245720001
~~~

**Parameter $y_0$**

~~~text
86970974506360959588883642769017201747623427816342767472182245792114022256
49102409725745553371290122476971251381629195643983152446647958615684871658
52273045228072113513263070242709441096076713404946620064712250639892455238
730272863864118553135258502177921985179149491417144626981851159268131228
~~~

**Number $C(N)$ of admissible residues**

~~~text
4833597509033997623208539071307296662515252418169341896294400000000000
~~~

The [local table](../support/set-01/local-counts.csv) lists 57 distinct primes from 73 through 935988481. Trial division verifies their primality, and their product is $N$. At every prime the residue of $y_0$ is nonzero, so independently changing signs gives $2^{57}$ different parameters. The count also includes other solutions.

## Local conditions

Fix $p\mid N$. We must have $y^2-4\ne0\bmod p$. Write $\epsilon=\pm1$ for its Legendre symbol. For each $t=\pm y$, let $x,x^{-1}$ be the two distinct roots of $X^2-tX+1$ over $\mathbb F_{p^2}$. Set

$$
 z=2+x,\qquad z'=2+x^{-1},\qquad z+z'=4+t,\qquad zz'=5+2t.
$$

Evaluation at the two roots detects equality in the quadratic quotient because the polynomial has no repeated root. We need $z^{N+1}=(z')^{N+1}=zz'$. If $zz'=0$ both roots of the translated polynomial would be zero, a contradiction. Otherwise the conditions are $z^N=z'$ and $(z')^N=z$. Set $r=z'/z$.

* For $\epsilon=1$ both roots lie in $\mathbb F_p$. We have $r^N=r^{-1}$ and hence $r^d=1$ with $d=\gcd(N+1,p-1)$.
* For $\epsilon=-1$ Frobenius exchanges the roots. Then $z^{N-p}=1$. Put $g=\gcd(N-p,p^2-1)$, $m=\gcd(N-1,p-1)=\gcd(g,p-1)$ and $s=g/m$. Thus $s\mid p+1$ and $r=z^{p-1}$ satisfies $r^s=1$. Also $(zz')^N=zz'$ implies $(5+2t)^m=1$.

## Complete enumeration

Both signs are required, so first take $0\le y\le(p-1)/2$ and restore both signs at the end, counting zero only once.

**Norm test.** For the inert case with $m\le2s$ enumerate all $m$th roots $a$ of unity in the prime field by powers of a generator of verified order $m$. Since $a=5+2y$, the least nonnegative residue of $a-5$ must be even. Divide it by two and require $(10-a)^m=1$ for the opposite sign.

**Trace test.** Use $k=d$ in the split case and $k=s$ in the remaining inert case. For every trace $U=r+r^{-1}$ of $r^k=1$ put $v=U+2$. Then

$$
 v=\frac{(4+t)^2}{5+2t},\qquad t=v-4\pm\sqrt{v(v-3)}.
$$

Take both square roots where they exist, omitting zero denominators and checking the other sign against the same trace table. The code verifies returned roots by squaring. It uses exponentiation when $p\equiv3\bmod4$ and otherwise Euler's criterion and Tonelli–Shanks.

To construct the table let $T_0=2$, $T_1=U$ and $T_{j+1}=UT_j-T_{j-1}$. Then $T_j(w+w^{-1})=w^j+w^{-j}$. The code tries $U=T_{e/k}(a)$ over $a\in\mathbb F_p$ for $e=p-1$ or $p+1$. The trace of a generator of the group of order $e$ occurs among these inputs, including for the norm-one group since inversion there is Frobenius. This supplies a trace of an element of order $k$. The tests $T_k(U)=2$ and $T_{k/q}(U)\ne2$ for every prime $q\mid k$ certify exact order because $w+w^{-1}=2$ implies $w=1$. Inverse elements have the same trace, so powers from zero to $\lfloor k/2\rfloor$ cover the whole table. For $k=1$ use the singleton containing 2.

**Final test.** For each candidate verify the Legendre symbol and both original equations by repeated squaring in the basis $1,Z$ with $Z=X+2$ and $Z^2=(4+t)Z-(5+2t)$. Exponent reduction modulo $p^2-1$ is valid since both translated roots are nonzero. The program also checks $y_0$ modulo $N$ with the unreduced exponent and compares the filtered sets for $p\le5000$ with full enumeration using $N+1$.

## Combining the results

If $I_p,S_p$ are the inert and split counts, the Chinese remainder theorem gives the product of the local choices. Requiring an odd number of inert choices for Jacobi symbol $-1$ yields

$$
 C(N)=\frac{\prod_{p\mid N}(S_p+I_p)-\prod_{p\mid N}(S_p-I_p)}{2}.
$$

Here $S_p=0$ at every prime and 57 is odd, so $C(N)=\prod I_p$. The largest local count is $I_{65329153}=8030$, and $I_{11131}=325$ includes zero. The split tests use 180 traces. For the inert tests 23 norm tables and 34 trace tables contain 8,430,111 entries altogether.

## Reproduction

Run the following in the extracted entry folder, using standard Python 3.11 or later with assertions enabled.

~~~sh
python -X utf8 -B support/set-01/local_count.py
~~~

The program compares all rows with the supplied table. The option `--verbose` prints each row as it is computed. The option `--table` prints a fresh table in place of the comparison. See [the command list](../SUPPORT.md).
