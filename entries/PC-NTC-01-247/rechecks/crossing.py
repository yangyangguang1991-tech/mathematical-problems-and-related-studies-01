"""Integer enclosures of every residual crossing in the two finite ranges."""
from math import factorial

S = 1 << 128


def ceil_ratio(a, b):
    return (a+b-1)//b


def first(q, r):
    b = r//2+1
    m = 2*r+100
    scale = S*q**b
    # Store the divisibility convolution. When d is reached, all its
    # smaller divisors have already contributed to numerator[d].
    numerator = [0]*(m+1)
    power = 1
    for d in range(1, r+1):
        power *= q
        weight = power - numerator[d]
        assert weight > 0 and weight % d == 0
        for j in range(2*d, m+1, d):
            numerator[j] += weight
    increments = []
    for j in range(r+1, m+1):
        power *= q
        increments.append((scale*numerator[j])//(j*power))
    tail = ceil_ratio(4*scale, (m+1)*(q-1)*q**(m//2))
    low = sum(increments)
    high = low+len(increments)+tail
    assert 0 < low <= high < scale and high <= 3*S
    left = right = scale
    lo = hi = 0
    for i in range(1, 55):
        left = left*low//(i*scale)
        right = ceil_ratio(right*high, i*scale)
        lo += left
        hi += right
    assert 6*S < factorial(55)
    hi += 1
    # Compare s sum(delta_j) to (s Lambda)(1-h_a), in scale S*s.
    x = h = 0
    for a in range(1, r+1):
        x += increments[a-1]
        h += S//(r+a)
        assert h+a < S
        if x*S > hi*(S-h):
            return a
        assert (x+a)*S < lo*(S-h-a), (q, r, a)
    raise AssertionError((q, r))


def rule(q, r):
    for a in range(1, r+1):
        k = (a+r%2)//2
        if 2*a*q**k + 4*k - (a+1) > 2*r:
            return a
    raise AssertionError((q, r))


def main():
    count = 0
    exceptions = []
    for r in range(1, 256):
        upper = 10*(r+1)+1 if r < 30 else 63
        for q in range(2, upper+1):
            a = first(q, r)
            expected = rule(q, r)
            if a != expected:
                exceptions.append((q, r, expected, a))
            count += 1
    assert count == 18652
    assert exceptions == [(3, 3, 1, 2), (2, 6, 4, 3), (3, 6, 2, 3),
                          (7, 7, 1, 2), (6, 12, 2, 3), (2, 50, 6, 7)]
    print("pairs", count)
    print("q r rule actual")
    for row in exceptions:
        print(*row)


if __name__ == "__main__":
    main()
