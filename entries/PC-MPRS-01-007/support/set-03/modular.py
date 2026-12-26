"""A finite certificate for simultaneous additive and multiplicative dominance modulo primes."""
from pathlib import Path
import json
import sys


def prime_divisors(n):
    factors = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def primes_below(end):
    return [p for p in range(2, end) if prime_divisors(p) == [p]]


def sum_cover(values, m):
    """Cyclic sumset as a bit mask. Rotation is addition modulo m."""
    mask = sum(1 << a for a in values)
    full = (1 << m) - 1
    result = 0
    for a in values:
        result |= ((mask << a) & full) | (mask >> (m-a))
        if result == full:
            break
    return result


def check_family(p):
    a = {2, p-3, p-1, *range(5, p-5, 2)}
    if p == 29:
        a = {1,3,5,7,9,11,14,16,19,21,23,25,27}
    assert len(a) == (p-3)//2
    assert all(0 < x < p and -x % p not in a and (x+1) % p not in a for x in a)
    assert sum_cover(a, p) == (1 << p) - 2
    factors = prime_divisors(p-1)
    g = next(k for k in range(2, p) if all(pow(k,(p-1)//d,p) != 1 for d in factors))
    logs = []
    x = 1
    for i in range(p-1):
        if x in a:
            logs.append(i)
        x = x*g % p
    assert x == 1 and len(logs) == len(a)
    assert sum_cover(logs, p-1) == (1 << (p-1)) - 1


def exact_sizes(a, p):
    inv = {x: pow(x, p-2, p) for x in a}
    return [len({f(x,y) for x in a for y in a}) for f in
            (lambda x,y: (x+y) % p, lambda x,y: (x-y) % p,
             lambda x,y: x*y % p, lambda x,y: x*inv[y] % p)]


def small_prime(p):
    """Test every nonempty subset up to scaling by first insisting that 1 belongs to it."""
    inv = [pow(x,p-2,p) for x in range(p)]
    count, successes = 0, []
    def visit(start, a, sums, diffs, products, quotients):
        nonlocal count
        count += 1
        if sums.bit_count() > diffs.bit_count() and products.bit_count() > quotients.bit_count():
            successes.append(a)
        for x in range(start, p):
            s, d = sums | (1 << (2*x % p)), diffs
            pr, qu = products | (1 << (x*x % p)), quotients
            for y in a:
                s |= 1 << ((x+y) % p)
                d |= (1 << ((x-y) % p)) | (1 << ((y-x) % p))
                pr |= 1 << (x*y % p)
                qu |= (1 << (x*inv[y] % p)) | (1 << (y*inv[x] % p))
            visit(x+1, a+(x,), s, d, pr, qu)
    visit(2, (1,), 1 << (2 % p), 1, 2, 2)
    assert count == 2**(p-2) and not successes
    return count


def main():
    small = {str(p): small_prime(p) for p in primes_below(23)}
    checked = [p for p in primes_below(16384) if p >= 23]
    for p in checked:
        check_family(p)
    example = [1,2,3,5,13,14,16,22]
    sizes = exact_sizes(example, 23)
    assert sizes == [20,19,22,20]
    report = dict(small_normalized_subsets_checked=small, first_prime=23,
                  first_prime_example=example, sum_difference_product_quotient=sizes,
                  finite_construction_prime_count=len(checked), finite_primes=checked,
                  exceptional_template_prime=29, extremal_size='(p-3)/2',
                  deterministic_proof_starts_at=16384, random_count_bound_starts_at=8192)
    target = Path(__file__).with_name('modular_certificate.json')
    if sys.argv[1:] == ['--write']:
        target.write_text(json.dumps(report, indent=2)+'\n', encoding='utf8')
    else:
        assert not sys.argv[1:] and report == json.loads(target.read_text(encoding='utf8'))
    print('small normalized subsets', small, 'verified primes', len(checked), checked[0], checked[-1],
          'witness sizes at p=23', sizes)


if __name__ == '__main__':
    main()

