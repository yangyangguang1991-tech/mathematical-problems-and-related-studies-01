"""Rational certificate for the bound 0.558 in the positive-deviation problem."""
from fractions import Fraction as F

def proof():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    d, kappa, beta = map(F, ('3.562145', '.58', '1.152'))
    alpha, U = F('.558'), F('.868')
    a = 1-alpha
    lo, hi = F('.199'), F('.27')
    assert F('1.782')*F(5,6)-F(1,3) < beta
    assert (d-1)*lo+beta*lo**2 < alpha
    assert min(lo-beta*lo**2, hi-beta*hi**2, kappa*hi) > 1/U-1
    print('Local bound for t/F(t):', U)

    knots = list(map(F, ('.9', '1.17', '1.94')))
    weights = list(map(F, ('.0834', '.058', '.25')))
    m, L = F('.1803'), F('.272')
    def phi(x):
        return sum(w*max(0,1-x/k) for w,k in zip(weights,knots))
    assert phi(0) == F('.3914')
    assert sum(w/k for w,k in zip(weights,knots)) < L
    assert max(x*L+m/x for x in [m,knots[-1]]) < 1/U
    assert d*(a-phi(0)) < m
    for x,y in zip([F(0)]+knots,knots):
        l = (phi(x)-phi(y))/(y-x)
        c = a + phi(x) - phi(0) + l*x
        # v*(c-l*v) attains its maximum at the clipped vertex.
        v = max(x,min(y,c/(2*l)))
        assert v*(c-l*v) < m
        # The second derivative of the cubic increases with z.
        assert a-phi(x)+2*l*(d+x) > 1/F('.76')
    print('Small-v bound and three convexity checks passed')

    knots_u = list(map(F, ('0', '.767', '.845', '.868')))
    values = [m, m, F('.316'), F('.365')]
    pivots = list(map(F, ('.805', '.855', '.853')))
    assert 2*a < 1/U and knots_u[-1] == U
    assert values[0] == values[1] == m == min(values)
    assert knots_u[1] >= F('.76')
    for k,w in zip(knots,pivots):
        A = (a-phi(k))*(d+k)**2/d
        B = k*(d+k)/d
        for x,y in zip(knots_u,values):
            assert A-2*B/w+B*x/w**2 <= y
    print('All tangent inequalities passed')
    area = sum((y-x)*(p+q)/2 for x,y,p,q in
               zip(knots_u,knots_u[1:],values,values[1:]))
    assert phi(0)+area == F('.5568773') < alpha
    print('Majorant cost:',phi(0)+area)
    print('Verified comparison with', alpha)

if __name__ == '__main__':
    proof()
