"""Rational checks for the Poisson concentration and deviation estimates."""
from fractions import Fraction as F
from math import factorial

def require(test):
    if not test:
        raise ArithmeticError('certificate check failed')

def row(text):
    return tuple(map(F, text.split()))

def exp_sum(x):
    return sum(x**i / factorial(i) for i in range(32))

def exp_upper(x):
    require(0 <= x <= 1)
    return exp_sum(x) + 2*x**32 / factorial(32)

# H_n - log(n+1) < gamma < H_n - log(n).
# Sum the atanh expansion of log(2).
n = 4096
# A sharper enclosure uses 1/(2(n+1)) and 1/(2n) for the error.
H = sum(F(1,k) for k in range(1,n+1))
low_log = 2 * sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(18))
high_log = low_log + F(3,3**37)
lo = H - 12*high_log - F(1,2*n)
hi = H - 12*low_log - F(1,2*(n+1))
require(0 < lo < hi < 1)
require(exp_sum(lo) > F('1.781') and exp_upper(hi) < F('1.781073'))
R, c, d, a, U = row('2.08 1.782 3.485 .448 .8443')
require(1-1/c < F('.44'))
require(exp_sum(F('.406')) > F('1.5'))
require(F('.44')*F('.406') < F('.18'))
require(exp_upper(1/R) < F('.91')*F('1.781'))
offset = F('.82')/(2*(4*R+1))
require(offset > F('.0439') and 2*offset < F('.09'))
require(F('1.781073')*(2-offset) < d)
print('Lost length at least',offset)
print('Concentration coefficient below',d)

# Bound the two integrals of theta times the concentration coefficient.
# At theta = j/N the exponent (1-theta)/theta is (N-j)/j.
def power_upper(j, N):
    scale = 10**8
    lo, hi = 0, scale
    lhs = N**(N-j)
    rhs = scale**j * (N-j)**(N-j)
    while hi-lo > 1:
        k = (lo+hi)//2
        if k**j * lhs >= rhs:
            hi = k
        else:
            lo = k
    require(hi**j * lhs >= rhs)
    return F(hi, scale)

N = 128
I = J = F(0)
for j in range(1, N+1):
    h, t = F(j-1, N), F(j, N)
    coefficient = c*(1+t)
    if j < N:
        other = exp_upper(t/2) * (1 + 2*t*power_upper(j, N))
        coefficient = min(coefficient, other)
    mass = (t*t-h*h)/2
    I += mass*coefficient
    J += (mass-(t**3-h**3)/3)*coefficient
require(I < F('1.30') and J < F('.345'))
print('Weighted integrals below', F('1.30'), F('.345'))

def Q(x):
    return 1+x-F('.8')*x**2-F('.22')*x**3

def upwards(x, scale=10**6):
    return F(-((-scale*x.numerator)//x.denominator), scale)


def exp_short(x):
    # Remainder from degree ten onward on the unit interval.
    require(0 <= x <= 1)
    acc = F(2)
    for j in range(10, 0, -1):
        acc = 1 + x*acc/j
    return acc


c0, h0 = row('1.7811 1.733')
require(c0 > F('1.781073') and exp_short(1/h0) < c0)


def concentration(t):
    require(t > h0 + 1)
    end = min(F(1), t - 1 - h0)
    total = 2*c0*(1-end)
    count = 32
    for i in range(count+1):
        r = end*i/count
        require(t-1-r >= h0)
        bound = c0 + max(exp_short(1/(t-1-r)), c0*(1+r)/(t-h0))
        total += bound * end/(2*count) * (1 if i in (0, count) else 2)
    return min(d, upwards(total))


r, s = row('.2295 .34')
d0 = concentration(1/r)
require(d0 < F('3.21') and Q(r)-F('3.21')*r > a)
require(min(Q(r), Q(s), exp_sum(s/2)) > 1/U)
print('Concentration at the cutoff', d0)
grid = [F(325+i, 100) for i in range(141)]
bounds = [concentration(t) for t in grid]
X = row('.768 .85 .92 .99 1.08')
m = a*X[0]/2
require(0 < X[0] and all(x < y for x,y in zip(X,X[1:])) and X[-1] < d)
K = [2*x*y/(x+y) for x,y in zip(X,X[1:])] + [2*X[-1]-X[-1]**2/d]


def line(i,z):
    x = X[i]
    return 2*m/x - m/d - m*z/x**2


def phi(z):
    return max([F(0)] + [line(i,z) for i in range(len(X))])


L = m/X[0]**2
require(1+m*L <= 1/U and K[-1]*L+m/K[-1] <= 1/U)
require(0 < phi(0) == a-m/d and phi(K[-1]) == 0 and K[-1] > m)
require(2*a < 1/U and K[-1] < d)
intervals = []
for i,(x,y) in enumerate(zip([F(0)]+K,K)):
    require(x < y and line(i,x) == phi(x) and line(i,y) == phi(y))
    print('Knot',i+1,y)
    for j in range(8):
        left = x + j*(y-x)/8
        right = x + (j+1)*(y-x)/8
        intervals.append((left, right, m/X[i]**2, a-phi(left), a-phi(right)))


def row_bound(p, u):
    # For each threshold, either t is large enough or v is below t_i/p.
    if p:
        choices = [(g/p, z) for g, z in zip(grid, bounds)]
    best = m
    for left, right, slope, ql, qr in intervals:
        D = d
        if p:
            for cutoff, z in choices:
                D = min(D, max(z, cutoff-left))
                if cutoff-left >= d:
                    break
        require(D > 0 and ql + 2*slope*(D+left) > 1/u)
        for z, q in ((left, ql), (right, qr)):
            val = (q*(D+z)**2 - z*(D+z)/u)/D
            best = max(best, val)
    return upwards(best)


start = F('.735')
nodes = [F(0)] + [start + (U-start)*j/192 for j in range(193)]
area = F(0)
for p, u in zip(nodes, nodes[1:]):
    require(p < u)
    area += (u-p)*row_bound(p, u)
require(nodes[-1] == U and phi(0)+area < F('.55195') < 1-a)
print('Rectangles', len(intervals)*(len(nodes)-1))
print('Area', area)
print('Integral coefficient', phi(0)+area)
print('Deviation bound', 1-a)


def example():
    # Upper bounds for the Dickman function at j/N, through j = 5N.
    n, scale = 500, 10**9
    rho = [scale]*(n+1)
    window = n*scale
    for j in range(n+1, 5*n+1):
        value = (window + j - 1)//j
        require((value-1)*j < window <= value*j)
        rho.append(value)
        window += value - rho[j-n]
    single = sum(F(rho[5*n-i-1], scale*i) for i in range(2*n, 7*n//2))
    double = F(0)
    for i in range(2*n, 3*n):
        y = F(3*n-i, 2*n)
        require(0 <= y <= F(1, 2))
        double += sum((-1)**(j+1)*y**j/j for j in range(1,6))/(2*i)
    at_five = F(20, 7)*(F(rho[-1], scale)+single+double)
    extra = F(20, 7)*(F(1, 500) + F(1, 2)*F(1, 100)*F(101, 100)/4)
    require(at_five < F('.49'))
    require(F('.49') + extra < F(1,2))
    print('Upper bound at five', upwards(at_five))
    print('Upper bound on the final interval', upwards(at_five + extra))


example()


def integral_margin():
    horizon = F(501, 100)
    gap = horizon - 5
    cutoff = F(1)
    retained = cutoff + F(7, 2) - 2 + gap
    deficit = horizon - retained
    mass = horizon * F(2, 1) / F(7, 2) * 5 / horizon
    require(mass == F(20, 7) and 2*mass > horizon)
    require(deficit == F(5, 2) and horizon - cutoff >= F(7, 2))
    # With a uniform shift on (0,1), the lost deficit is (Y-gap)_+.
    margin = (cutoff-gap)**2 / (2*cutoff)
    upper = F(1, 2) - margin/(2*(deficit+horizon))
    require(margin == F(9801, 20000))
    require(upper == F(140399, 300400) and upper < F(1, 2))
    print('Gain in the integral comparison', margin)
    print('Deviation bound for the example', upper)


integral_margin()


def oscillating_controls():
    left, right = F(9, 20), F(19, 20)
    offset = F(3, 500)

    def phi(t):
        return t - F(11, 25) - F(2, 3)*t**5

    def slope(t):
        return 1 - F(10, 3)*t**4

    require(slope(left) > 0 > slope(right))
    require(all(-offset < phi(t) < 0 for t in (left, right)))
    # Integrate the expanded polynomial, retaining exact coefficients.
    terms = [(3, 5*(offset-F(11, 25))), (4, F(5)), (8, -F(10, 3))]
    loss = sum(w*(right**(k+1)-left**(k+1))/(k+1) for k, w in terms)
    require(F(5, 4)*(F(11, 25)-offset) == F(217, 400))
    require(loss < F(1, 9) - F(1, 120))
    require(F(1, 2) - F(1, 120)/8 == F(479, 960))
    print('Loss integral upper bound', loss)
    print('Strict deviation bound for oscillating controls', F(479, 960))


oscillating_controls()


def lower_control():
    """Section 9. Exact lower sums for the one-sided condition."""
    from math import ceil

    c, e = F(1, 5), F(4, 5)
    m, h = F(69, 200), F(9, 20)
    cap, scale = F(697, 200), 100000
    mesh, cells = 20, 70

    def fifth_upper(x):
        a, b = 0, 10**6
        require(0 <= x <= 1)
        while a < b:
            mid = (a+b)//2
            if F(mid, 10**6)**5 < x:
                a = mid+1
            else:
                b = mid
        return F(b, 10**6)

    def poly(r):
        return 1+r-F(4, 5)*r*r-F(11, 50)*r**3

    require(poly(F(10, 53))-cap*F(10, 53) > F(1, 2))
    require(F(89, 250)*(1-F(5, 3)/50+F(9, 8)/375-F(4, 3)/2500) > m)
    require(e*sum((h/e)**k/factorial(k) for k in range(1, 5)) > F(3, 5))
    require(F(31, 100)/h < 2*m)
    # Right-continuous values on intervals [j/20, (j+1)/20).
    f = [1-2*m]*25
    for j in range(25, 106):
        lo, hi = F(mesh, j+1), F(mesh, j)
        g = max(min(poly(lo), poly(hi)),
                sum((3*lo/5)**k/factorial(k) for k in range(5)))
        low = max(m, c*g+m*(e-hi), g*(1-e*fifth_upper(hi/e)), g-cap*hi)
        f.append(F(ceil(scale*max(0, 1-2*low)), scale))
    for j in range(104, -1, -1):
        f[j] = max(f[j], f[j+1])
    require(f[0] == F(31, 100))
    phi = [F(0)]
    for val in f:
        phi.append(phi[-1]+val/mesh)

    # Interior y intervals. The boundary y=53/10 is also tested in the tail.
    bounds = []
    for i in range(cells):
        a, b = F(i, cells), F(i+1, cells)
        row = []
        for k in range(25, 106):
            l, r = F(k, mesh), F(k+1, mesh)
            lower_w = max(0, 1-(1-a)/(l*a*h)) if a else 0
            price = (phi[k]-l*f[k])*lower_w + phi[k+1]/(r*h)
            row.append((l*a, b*r, price))
        bounds.append((a, b, row))

    results = []
    for j in range(25, 106):
        u, v = F(j, mesh), F(j+1, mesh)
        coeff = 1+F(3, 5)/v

        def kernel(t):
            return min(F(1), coeff*(1-t/u))

        lower = []
        for a, b, row in bounds:
            high = v-(1-b)/e
            values = [price+min(1, coeff*max(1-right/u, (1-b)/(e*v)))
                      for low, right, price in row if low <= high]
            # The last interval has no finite upper endpoint in y.
            for t in (F(53, 10)*a, (1-a)/h, high):
                if F(53, 10)*a <= t <= high:
                    z = a/(t*h)+max(0, 1-(1-a)/(t*h)) if t else 0
                    values.append(kernel(t)+phi[-1]*z)
            require(bool(values))
            lower.append(min(values))
        for i in range(40):
            a, b, _ = bounds[i]
            upper_tau = min(5*(1-a)/3, v-(1-b)/e)
            before = sum(kernel(upper_tau-(a-F(k+1, cells))/e)
                         for k in range(i))
            margin = (before+sum(lower[i+1:]))/cells-phi[j+1]
            require(margin > F(7, 1000))
            results.append((margin, j, i))
    low, j, i = min(results)
    require(len(results) == 3240 and (j, i) == (100, 39))
    require(phi[-1] == F(1099261, 1000000))
    print("One-sided condition, cells", len(results))
    print("Primitive at 53/10", phi[-1])
    print("Minimum margin, cell", low, j, i)


lower_control()
