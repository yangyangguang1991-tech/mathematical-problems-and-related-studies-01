# A long certified interval for the two Beatty sequences of Euler's constant

Yang-Guang Yang · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544)

Mathematical Problems and Related Studies, Volume I · [PC-MPRS-01-010](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-010) · v1.0.0

[Local article](../papers/manuscript.pdf) · [Exact calculation](verify010.py) · [Expected output](expected.txt)

**Abstract.** Each integer from $1$ through $10^{434012}$ occurs exactly once in the combined sequences [A093609](https://oeis.org/A093609/internal) and [A093610](https://oeis.org/A093610/internal) of Gary W. Adamson. We give an integer certificate and the best guarantee from its particular strict enclosure. Complementarity on all positive integers is equivalent to the irrationality of $e^\gamma$. The finite result leaves that question open.

## 1. Which rational parameters cause the first failure?

Let $\gamma$ denote Euler's constant. For a variable $k>0$, consider $\lfloor n(1+k)\rfloor$ and $\lfloor n(1+1/k)\rfloor$ for $n=1,2,\ldots$. Set $\alpha=1/(1+k)$. The two counts through an integer $m\ge0$ are $\lceil(m+1)\alpha\rceil-1$ and $\lceil(m+1)(1-\alpha)\rceil-1$. The ceilings come from strict inequalities before taking floors. Their sum is $m-\mathbf1_{\{(m+1)\alpha\in\mathbb Z\}}$. First differences give the multiplicity at $m\ge1$ as
$$
 1+\mathbf1_{\{m\alpha\in\mathbb Z\}}
  -\mathbf1_{\{(m+1)\alpha\in\mathbb Z\}}.
$$
If $k=p_0/q_0$ in lowest terms, the first omission is $p_0+q_0-1$ and the first duplicate is $p_0+q_0$. An irrational parameter has neither.

The [integer data](columns.hex) are six unsigned hexadecimal integers $L,H,A,B,C,D$, one per line. With $N=2^{2883603}$ they satisfy
$$
 \begin{gathered}
 0<L<H,\quad BC-AD=1,\quad AN\le BL,\quad DH\le CN,\\
             L(B+D)<N(A+C)<H(B+D).
 \end{gathered} \tag{1}
$$
Any positive rational $p_0/q_0$ strictly inside $(L/N,H/N)$ has
$$
 (p_0,q_0)=(Cq_0-Dp_0)(A,B)+(Bp_0-Aq_0)(C,D)
$$
with positive integer multipliers. The mediant $(A+C)/(B+D)$ is reduced by the determinant identity and attains the least possible sum. Thus the largest initial interval guaranteed by this enclosure ends at
$$
 R=A+B+C+D-2,\qquad 10^{434012}\le R<10^{434013}.
$$
Its first twenty decimal digits are $64716066556644988671$. The mediant need not be the true parameter. We now prove $L/N<e^\gamma<H/N$.

## 2. Integer evaluation of a Bessel quotient

We use the Brent–McMillan identity in [Brent and Johansson, equation (1.1)](https://maths-people.anu.edu.au/~brent/pd/rpb256.pdf#page=1), also obtained from [DLMF 10.31.2](https://dlmf.nist.gov/10.31#E2). Put
$$
 n=2^{19},\quad K=4n,\quad p=11n/2=2883584,\quad W=2^p,
 \qquad N=nW .
$$
Write $w_j=n^{2j}/(j!)^2$, $H_j=\sum_{i=1}^j1/i$, $I=\sum_{j\ge0}w_j$, $S=\sum_{j\ge0} H_jw_j$, with truncations $I_K,S_K$ through $j=K$. Here $H_0=0$ and $I=I_0(2n)$ in modified Bessel notation. Then
$$
 \gamma+\log n=S/I-K_0(2n)/I .
$$
For clarity, [DLMF 10.32.1](https://dlmf.nist.gov/10.32#E1) on $0\le\theta\le1/\sqrt n$ gives $I\ge e^{2n-1}/(\pi\sqrt n)$ since $\cos\theta\ge1-\theta^2/2$. By [DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9) and $\cosh t\ge1+t^2/2$ we have $0<K_0(2n)\le e^{-2n}\sqrt{\pi}/(2\sqrt n)$. Thus $K_0(2n)/I<12 e^{-4n}<1/W$ using $\log2<0.7$.

The omitted weights have successive ratios below $1/16$. Since $H_j\le j$ and the harmonic numbers increase,
$$
 0<S/I-S_K/I_K\le
 \frac{w_K}{I_K}\sum_{i\ge1}(K+i)16^{-i}
 <(K+1)w_K/I_K<1/W.
$$
The final strict comparison is made on integers. Hence for $a=\lfloor WS_K/I_K\rfloor$,
$$
                 (a-1)/W<\gamma+\log n<(a+2)/W. \tag{2}
$$

The function `series` evaluates a block $(i,j]$. Write $r=j!/i!$, $u=n^{2(j-i)}$, $h=r(H_j-H_i)$,
$$
 t=r^2\sum_{l=i+1}^j w_l/w_i,\qquad
 v=r^3\sum_{l=i+1}^j(H_l-H_i)w_l/w_i .
$$
These are integers. Joining $(u,r,h,t,v)$ to the following block $(w,s,j',l,y)$ gives
$$
 (uw,\ rs,\ hs+j'r,\ ts^2+ul,\ vs^3+u(ry+hls)).
$$
This follows by separating the harmonic contribution of the first block. A singleton ending at $b$ gives $(n^2,b,1,n^2,n^2)$. At the root, $I_K=(t+r^2)/r^2$, $S_K=v/r^3$, $w_K=u/r^2$. This proves the integer formulas used for the last tail test and for $a$.

## 3. Exponentiation and the bracket

Take $Y=(a-1)/2^{p+64}$. The integer check $2<a<32W-3$ gives $0<Y<2^{-59}$. Split $Y$ into successive blocks of binary places ending at depths $128,256,512,\ldots$, clipping the last depth to $p+64$. A nonzero block is $X=x/2^d<2^{-b}$ where $b=59$ at the first step and otherwise equals the preceding depth. For $k=\lceil p/b\rceil$, keep the exponential series through degree $k$. The first omitted term is at most $X^{k+1}<1/W$ and subsequent ratios are below $1/2$. The code computes the truncated sum exactly by joining adjacent subproducts of the ratios $x/(2^d j)$ for $1\le j\le k$. A block stores the full product $u/r$ and the sum of its nonempty prefix products $t/r$. Joining to $(v,s,z)$ gives $(uv,rs,ts+uz)$.

If $c$ is the floor of $W$ times the truncated sum, the exponential of that block lies between $c/W$ and $(c+3)/W$. Multiply these positive intervals, rounding outward on the grid $1/W$. By (2) the scaled input differs from $Y$ by less than $3/(2^{64}W)$. The derivative of the exponential below $1$ is less than $3$, so adding one grid unit to the upper endpoint suffices. After 64 squarings, rounding outward at each step, the grid integers bound $e^\gamma n$ strictly. These are $L,H$ above.

The bracket search starts with $0/1$ and $1/0$ and takes maximal runs of steps of the Stern–Brocot search. For speed it may first solve an interval widened by discarding low binary places and rounding outward. If the resulting left and right columns are $(u,v)$ and $(w,z)$, the remaining coordinate of a number $x$ is $(vx-u)/(w-zx)$. In the original coordinates it is recovered as $(u+wy)/(v+zy)$ from that coordinate $y$. In particular the first new column is $v$ times the old left column plus $u$ times the old right column. The search is dispensable for verification because (1) checks its complete output.

## 4. Reproduction and limitations

Run the commands in this directory. The checked environment used CPython 3.12 and python-flint 0.8.0 with FLINT 3.3.1. The first command needs only the Python standard library.

```text
python crosscheck.py
python -m pip install -r requirements.txt
python verify010.py
python crosscheck.py --arb
```

The [standalone checker](crosscheck.py) reads all six integers and verifies (1), the decimal bounds, the leading digits and the eight SHA-256 digests with Python integers. The [generator](verify010.py) recomputes the enclosure and both columns using exact integer operations. Compare its complete output with [the recorded output](expected.txt). Each digest is for the lowercase hexadecimal representation without a prefix, spaces, leading zeros or line terminator. The optional Arb check separately bounds $Ne^\gamma$ using ball arithmetic and checks that the whole unit interval containing it lies strictly between $L$ and $H$. See [the margins](crosscheck.txt). It shares the FLINT library with the generator. The integer proof does not rely on that library's special-function evaluation.

The classical Beatty criterion and the Brent–McMillan method are prior results. The computation here concerns these two particular sequences and this specified enclosure. [Murty and Tanabe, Theorem 1.1](https://tildesites.bowdoin.edu/~ntanabe/non-vanishing_2.pdf#page=1) give a sufficient condition involving a central value and derivative of an Artin $L$-function. No instance satisfying both conditions is produced here.
