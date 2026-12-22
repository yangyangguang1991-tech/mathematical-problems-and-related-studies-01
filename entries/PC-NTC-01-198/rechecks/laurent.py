"""Exact coefficient checks. The default uses Python's standard library.
The optional --long run requires python-flint 0.8.0."""
import hashlib
import json
import math
from fractions import Fraction


def hypergeom(b, n, rational):
    values = [rational(1)]
    for k in range(n):
        values.append(values[-1] * (2*k+1)**2 / ((4*k+b)*(k+1)))
    return values


def product(a, b, n):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(n+1)]


def signed_power(a, exponent, n):
    """x f'=e x a'/a f, with f(0)=a(0)=1."""
    ans = [Fraction(1)]
    for k in range(1, n+1):
        ans.append(sum(((exponent+1)*i-k)*a[i]*ans[k-i] for i in range(1,k+1))/k)
    return ans


def diagonal_values(nmax):
    t3, t5 = [hypergeom(b, nmax, Fraction) for b in (3,5)]
    values = []
    for n in range(1,nmax+1):
        p3 = signed_power(t3,4*n+1,n)
        p5 = signed_power(t5,1-4*n,n)
        p = product(p3,p5,n)
        a = sum((-1)**j*math.comb(n-1,j)*(p[n-j]-2*p[n-j-1]) for j in range(n))
        values.append(-a/2)
    return values


def reversion_values(nmax):
    from flint import ctx, fmpq, fmpq_series
    order = nmax+2
    ctx.cap = order
    t3, t5 = [fmpq_series(hypergeom(b,order-1,fmpq),prec=order) for b in (3,5)]
    y = fmpq_series([0,1],prec=order)
    s = y/(1-y)*(t5/t3)**4
    y_of_s = s.reversion()
    # H is evaluated in the inverse parameter, independently of the diagonal formula.
    h = ((1-2*y)*(t3*t5)**2)(y_of_s)
    assert h[0] == 1
    return [Fraction(int(-h[n].numerator), 2*int(h[n].denominator)) for n in range(1,nmax+1)]


def primes_upto(n):
    sieve = bytearray(b"\x01")*(n+1)
    sieve[:2] = b"\x00\x00"
    for p in range(2,math.isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = b"\x00"*len(range(p*p,n+1,p))
    return [p for p in range(n+1) if sieve[p]]


def audit(values):
    primes = primes_upto(4*len(values)+1)
    prime_set = set(primes)
    fac = 1
    data, first, sharp = [], [], []
    for n,c in enumerate(values,1):
        for k in range(4*n-3,4*n+1):
            fac *= k
        assert c > 0 and c.numerator*pow(c.denominator,-1,16)%16 == (9,7,1,15)[(n-1)%4]
        raw = c.denominator
        for p in primes:
            if p > 4*n+1:
                break
            while raw%p == 0:
                raw //= p
        assert raw == 1
        if 4*n+1 in prime_set:
            assert c.denominator%(4*n+1)==0 and c.denominator%(4*n+1)**2!=0
            sharp.append(n)
        den0 = (fac*c).denominator
        den5 = den0 // math.gcd(den0,math.prod(range(4*n+1,4*n+6)))
        predicted = math.prod(p for p in primes if p%4==1 and (4*n)%(p-1)==0 and (4*n-1)%p!=0)
        assert den0==predicted
        assert den5==math.prod(p for p in primes if predicted%p==0 and all((4*n+j)%p for j in range(1,6)))
        for den,cutoff in [(den0,4*n+2),(den5,n)]:
            rem = den
            for p in primes:
                if p > rem:
                    break
                if rem%p==0:
                    assert p%4==1 and p<cutoff
                    rem //= p
                    assert rem%p != 0
            assert rem==1
        if den5>1 and len(first)<12:
            first.append([n,str(den5)])
        data.append([n,str(c.numerator),str(c.denominator),str(den0),str(den5)])
    payload = "\n".join(",".join(str(x) for x in row) for row in data)+"\n"
    return {"n_max":len(values),"sha256_exact_rows":hashlib.sha256(payload.encode("ascii")).hexdigest(),
            "row_encoding":"n,numerator,denominator,denominator((4n)!c_n),denominator((4n+5)!c_n) with one LF per row",
            "first_eight":[str(c) for c in values[:8]],"last_index_mod16":int(values[-1].numerator*pow(values[-1].denominator,-1,16)%16),
            "first_nonintegral_examples_after_full_factorial":first,
            "n_with_4n_plus_1_prime":sharp,"exact_denominator_formula_checked_for_every_n":True,"all_checks":True}


from fractions import Fraction as F


def product_coeff(a, b, n):
    return sum((a[j]*b[n-j] for j in range(n+1)), F(0))


def ramanujan(initial_q, order):
    p, q, r = [F(0)], [F(initial_q)], [F(0)]
    for n in range(order):
        p.append((product_coeff(p,p,n)-q[n])/(12*(n+1)))
        q.append((product_coeff(p,q,n)-r[n])/(3*(n+1)))
        r.append((product_coeff(p,r,n)-product_coeff(q,q,n))/(2*(n+1)))
    return p


def log_integral(derivative, order):
    y = [F(1)]
    for n in range(order):
        y.append(product_coeff(y,derivative,n)/(n+1))
    return y


def coefficients(count):
    order = 4*count+2
    p, s = ramanujan(1,order), ramanujan(-1,order)
    g = log_integral([(a+b)/6 for a,b in zip(p,s)], order)
    j = log_integral([b-a for a,b in zip(p,s)], order)
    assert j[:3] == [1,0,F(1,12)]
    denom = [24*a for a in j[2:]]
    numerator_factor = [j[0]+1]+j[1:]
    h = []
    for n in range(4*count+1):
        rest = sum((denom[a]*h[n-a] for a in range(1,n+1)), F(0))
        h.append((product_coeff(g,numerator_factor,n)-rest)/denom[0])
    assert h[0] == 1 and all(not x for i,x in enumerate(h) if i%4)
    return [-h[4*n]*(-2304)**n/2 for n in range(1,count+1)]



def test(full=False):
    from sys import set_int_max_str_digits
    set_int_max_str_digits(20000)
    z = coefficients(48)
    assert z[:24] == diagonal_values(24)
    known = ["7/15","57/175","47953/482625","28647821/1206079875",
             "21064211/3897196875","140089261833377/118706391513084375",
             "7572730553099/30813510149296875","7162997611208195563/144310550800696358203125"]
    assert list(map(str,z[:8])) == known
    if full:
        via_inverse = reversion_values(400)
        assert via_inverse[:48] == z
        z = via_inverse
    report = audit(z)
    report["ramanujan_terms"] = 48
    report["diagonal_terms"] = 24
    report["reversion_terms"] = 400 if full else 0
    N = len(z)
    data = [a.numerator*pow(a.denominator,-1,2**(N+8)) % (2**(N+8)) for a in z]
    def val(n):
        return (n & -n).bit_length()-1 if n else N+8
    for i,x in enumerate(data):
        for j,y in enumerate(data[:i]):
            assert val(x-y) == (1 if (i-j)%2 else val(i-j)+2)
    db = [v*(-1)**i for i,v in enumerate(data)]
    valuations = []
    for r in range(N):
        if r:
            assert 4*val(db[0]) >= 3*r+5
        valuations.append(val(db[0]))
        db = [b-a for a,b in zip(db,db[1:])]
    assert valuations[:4] == [0,5,3,4]
    report["differences"] = N*(N-1)//2
    report["initial_difference_valuations"] = valuations[:12]
    cnt = 0
    for p in primes_upto(4*N+1):
        if p%4 != 1:
            continue
        d = (p-1)//4
        b = (-1)**d*math.comb(2*d,d)**2 % p
        for n,c in enumerate(z,1):
            w = p*math.factorial(4*n)*c
            u = w.numerator*pow(w.denominator,-1,p) % p
            k,r = divmod(n,d)
            assert 2*u%p == (0 if r else (k+1)*pow(b,k,p)%p)
            cnt += 1
    report["split_prime_residues"] = cnt
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    import sys
    if sys.argv[1:] not in ([],["--long"]):
        raise SystemExit("usage: python laurent.py [--long]")
    test(bool(sys.argv[1:]))
