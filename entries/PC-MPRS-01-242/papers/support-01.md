# Transport estimates and interval certificates

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-242](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-242) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We use the notation of [the paper](manuscript.pdf). The first part gives details on the passage from lattice masses to transport. The second part describes the error bounds in the [integer interval routines](../rechecks/intervals.py) and [constant calculations](../rechecks/constants.py). The [reproduction guide](../REPRODUCE.md) gives the commands. These scripts need no stored numerical input.

## 1. Occupancy and the sign of the transport integral

The cell $(0,x_1]$ contains infinitely many points almost surely. Their coordinate sum is finite almost surely, since its expectation is $x_1$. This is the reason the first occupancy indicator is constant. For each cell the variance removed by conditioning is $(x_i^2-x_{i-1}^2)/2-\Delta_i x_{i-1}=\Delta_i^2/2$. With the regular grid this is the coupling of [Arratia, Barbour and Tavaré, (6.2)](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT06.pdf#page=14) and [(6.3)](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT06.pdf#page=15).

Put $w(v)=1/v-1/2$ for $1\le v\le2$ and zero elsewhere. Extend $\rho$ by zero below zero. In differentiating $Q=-\ell\rho+w*\rho$ on the positive half-line we must include the jump of $w$ at 1. Since $w(2)=0$, we get

$$
Q'=-\ell\rho'+\rho(u-1)/2-J=K
$$

almost everywhere. The second equality uses $u\rho'(u)=-\rho(u-1)$ above one. Since $\int w=\ell$ and $c\int\rho=1$, Fubini gives $\int Q=0$ and

$$
 c\int_0^\infty uQ(u)\,du=\int_1^2 v w(v)\,dv=1/4.
$$

Thus the integral of $B_0^*(x)=-\int_0^xQ$ is positive. This also checks the sign of the leading functional in Section 19 up to the harmless choice of which law is subtracted.

## 2. Integrating the lattice remainder

Write $m=\lfloor u/h\rfloor$ and $\theta=\{u/h\}$. Up to $u=2$ the cumulative error from the summable estimate [I, (7)] is uniformly $O(h)$. The sum of initial deviations is $D+e_m$, where $\int_0^2|e_m|\,du\le h\sum |e_j|=O(h)$. On the complete cells apply the trapezoidal estimate for $\rho$ and a rectangle estimate for $K$. The fractional cell contributes $-\theta\rho(u)+O(h)$. The two trapezoidal endpoints contribute $(1+\rho(u))/2+O(h)$. Combining the constant endpoint with $D/c=-\beta$ gives $-\ell$.

Above 2 use right tails, since the cumulative sum of a nonzero total error on an infinite interval would not be integrable. The integral of the absolute tail of a remainder sequence is at most $\sum_{jh>2}jh\,|r_j|$. The relative estimate (4) bounds this by $O(h)$ through $6\log n$. Beyond that cutoff use the exponential moments of both sums and the factorial decay of the Dickman function. The corresponding quadrature errors are bounded by $h$ times the first absolute moments of the variation measures of $\rho'$ and $K$. The delay equation gives convergence of these moments. This proves the integrated error used in (10).

On each cell the average over a full period of the absolute value of $Q+(1/2-\theta)\rho$ is $Q+(\rho/2-Q)_+^2/\rho$, since $Q\ge-\ell\rho>-\rho/2$. Freezing both functions at one endpoint costs $O(h)$ in total by bounded variation. The mean of $Q$ is zero, leaving the positive-part integral of Section 18.

## 3. Directed arithmetic

Every interval endpoint is an integer in units of $10^{-42}$. Division rounds down at the left and up at the right. Multiplication takes the extreme values of four products. Reciprocal intervals exclude zero. For $1\le z\le2$ use $w=(z-1)/(z+1)\le1/3$ in the odd-power series for $2\operatorname{atanh}w$. After 47 terms the error is at most $2\cdot3^{-95}/(95(1-1/9))$. For the exponential on $[-1,0]$ the alternating remainder after degree 49 is bounded by $1/50!$. One extra unit suffices in each case.

For the Euler constant, the routine for the transport integral uses $H_{128}$ through the correction involving $B_8$. The next term is positive and bounds the remainder by $1/(132\cdot128^{10})$. This follows by a finite geometric expansion of the denominator in

$$
 H_m-\log m-\gamma=\frac1{2m}-2\int_0^\infty\frac{t\,dt}{(m^2+t^2)(e^{2\pi t}-1)}.
$$

The second program recomputes the higher-precision floors for $\gamma$ and $c$ by the rational method of [I, Section 12]. It imports the [coefficient certificate](../rechecks/certificate.py) directly. Each floor is expanded to an interval of one unit at its original scale before conversion. This also permits comparison with the input used by the distributed calculation in the support directory.

## 4. The unit-intensity constant

For $s=1-z$ the series in Section 21 are

$$
 J(z)=\log\phi(1-z)=\sum_{j\ge1}\frac{(z-1)^j}{j\,j!},\qquad
 2L(1-z)=e^{z-1}-z-\sum_{j\ge2}\frac{(2^j-2)(z-1)^j}{(j-1)j!}.
$$

Since the coefficient norm of $(z-1)^j$ is $2^j$, each tail from $j=66$ is bounded by $2\cdot4^{66}/66!$. Exponentiating the first series by the derivative recurrence and multiplying by the second requires only degrees zero through four. The signs $b_0<0$, $b_3>0$, $b_4<0$ suffice because the positive indices form an initial interval starting at one by Section 20. The resulting enclosure is

$$
0.084175306817243747897222839931955672065344
 \le C(1)\le
 0.084175306817243747897222839931955672065402.
$$

## 5. Ordinary transport

For $u=2+t$ put $I(t)=\int_0^t\log(1+w)/(2+w)\,dw$. Then

$$
\begin{aligned}
 \rho(2+t)&=1-\beta-\log(1+t/2)+I(t),\\
 R_*(2+t)&=\tfrac12-\beta^2-\beta\log(1+t/2)+(2+\beta)I(t)\\
 &\quad-\tfrac12((1+t)\log(1+t)-t).
\end{aligned}
$$

The Taylor coefficients of the integrand satisfy $2g_j=(-1)^{j+1}/j-g_{j-1}$ and $g_0=0$, hence $|g_j|\le1$. The integrated remainder after degree 33 of the integrand is at most $2/16^{35}$ for $0\le t\le1/16$. Opposite signs bracket the offset of the root in $[0.0617537873,0.0617537893]$. With $|R_*'|<2$ and $\rho>1/5$ there, replacing the endpoint by the midpoint costs at most $20\cdot10^{-27}/3$.

For composite Simpson quadrature use each analytic piece separately. On the first piece $u=1+x$, $0\le x\le1$, extend to disks of radius $1/16$ about the real arguments. The logarithm changes by at most $1/15$, giving $|\rho|\ge0.30-1/15$ and $|R_*|\le0.7+1/32+1.7/15<1$. On the second piece the disks lie in $|t|\le1/8$, so $|\log(1+t)|\le1/7$, $|\log(1+t/2)|\le1/15$ and $|I|\le1/105$. Hence $|\rho|>1/5$ and $|R_*|<1$ there as well. The fourth derivative of $R_*^2/\rho$ is bounded by $4!\cdot20\cdot16^4$ by Cauchy's estimate. Multiplying by the interval length and the fourth power of the mesh divided by 180 controls each Simpson remainder. The result is

$$
0.3555052618959239843<C_1^*<0.3555052619420636676.
$$

## 6. Lattice parameters and the constrained metric

The thirteen intervals use the root equations for $a,r$ and opposite endpoint signs. The test for $r$ uses $-rK(r)$ with the variable endpoint in place of $r$. In differentiating $K$ the numerator vanishes at its root, and the interval for $K'(r)$ is strictly negative. The coefficient of $e$ in $b_1'$ is $k'+1/r^2$ with $k'=1/(r(r-1))-\log(r-1)/r^2$. The three entries beginning with cY include the factor $c$.

For $M_i(t)=\int_0^{2+t}u^i Q(u)\,du$ the initial pieces give

$$
 M_0(0)=-2\ell-1/4+(\beta+1/2)(2\beta-1),\quad
 M_1(0)=-2\ell-5/12+(\beta+1/2)(2\beta-3/4).
$$

We have $Q(2)=\beta\ell$ and
$$
Q'(2+t)=\frac{\ell}{2+t}+\tfrac12\log(1+t)-(2+\ell)\frac{\log(1+t)}{2+t}.
$$

The coefficients of $Q(2+t)$ have absolute value below four. Through degree 180 and for $0\le t\le0.54$, the two integrated tails are bounded by $12(0.54)^{181}/(1-0.54)<10^{-45}$. The program pads both intervals by an additional unit at its working scale. For the endpoint $b$ of (11) the equation is $M_0(b)+\ell b=0$ since $0<b<1$. Interchanging the integrals gives

$$
 c\int_b^{2+b}B_0^*(u)\,du=c\left(M_1(b)-(b+2)M_0(b)-\ell b^2/2\right).
$$

The resulting interval is contained in $[0.1983430876066563325698,0.1983430876066563325721]$. Read the two endpoints of each reported interval before rounding any further decimal digits.
