"""Check the count at 23 using ordinary modular multiplication and inversion."""
from collections import Counter
from math import comb

p = 23
inv = [0] + [pow(v, p-2, p) for v in range(1, p)]
tested = Counter()
mptq = Counter()
both = Counter()


def extend(chosen, sums, diffs, prods, quot):
    k = len(chosen)
    tested[k] += 1
    if prods.bit_count() > quot.bit_count():
        mptq[k] += 1
        if sums.bit_count() > diffs.bit_count():
            both[k] += 1
    for y in range(chosen[-1]+1, p):
        a = sums | (1 << ((2*y) % p))
        b = diffs
        c = prods | (1 << ((y*y) % p))
        d = quot
        for x in chosen:
            a |= 1 << ((x+y) % p)
            b |= (1 << ((x-y) % p)) | (1 << ((y-x) % p))
            c |= 1 << ((x*y) % p)
            d |= (1 << ((x*inv[y]) % p)) | (1 << ((y*inv[x]) % p))
        extend(chosen+(y,), a, b, c, d)


def unscale(values):
    assert all(v*(p-1) % k == 0 for k, v in values.items())
    return {k: v*(p-1)//k for k, v in sorted(values.items())}


if __name__ == "__main__":
    extend((1,), 4, 1, 2, 2)
    assert tested == {k: comb(21, k-1) for k in range(1, p)}
    assert unscale(both) == {8: 22, 9: 66, 10: 66}
    total = sum(unscale(mptq).values())
    print("Normalized subsets", sum(tested.values()))
    print("Product-dominant sets", total)
    print("Simultaneous sets by size", unscale(both))
    assert total == 15224
