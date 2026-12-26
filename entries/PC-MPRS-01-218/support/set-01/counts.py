"""Count the eight parity-separated classes from the literal definitions."""
from itertools import pairwise

CHAIN = (("ed", "od"), ("od", "ed"), ("od", "eu"), ("eu", "od"),
         ("ed", "ou"), ("eu", "ou"), ("ou", "ed"), ("ou", "eu"))

def counts(lower, upper, limit):
    """Scan possible sizes in increasing order and remember whether an upper part occurred."""
    only_lower = [1] + [0] * limit
    has_upper = [0] * (limit + 1)
    for part in range(1, limit + 1):
        is_lower = (part % 2 == 0) == (lower[0] == "e")
        distinct = (lower if is_lower else upper)[1] == "d"
        indices = range(limit, part - 1, -1) if distinct else range(part, limit + 1)
        for total in indices:
            if is_lower:
                only_lower[total] += only_lower[total - part]
            else:
                has_upper[total] += has_upper[total - part] + only_lower[total - part]
    return [x + y for x, y in zip(only_lower, has_upper)]

def partitions(total, maximum):
    if not total:
        yield ()
    for part in range(min(total, maximum), 0, -1):
        for rest in partitions(total - part, part):
            yield (part,) + rest

def allowed(parts, lower, upper):
    low = [x for x in parts if (x % 2 == 0) == (lower[0] == "e")]
    high = [x for x in parts if (x % 2 == 0) == (upper[0] == "e")]
    return (not low or not high or max(low) < min(high)) and (
        lower[1] == "u" or len(set(low)) == len(low)) and (
        upper[1] == "u" or len(set(high)) == len(high))

if __name__ == "__main__":
    limit = 1500
    table = [counts(*classes, limit) for classes in CHAIN]
    for n in range(25):
        parts = list(partitions(n, n))
        for cls, row in zip(CHAIN, table):
            assert row[n] == sum(allowed(p, *cls) for p in parts)
    for i, (left, right) in enumerate(pairwise(table), 1):
        bad = [n for n, (x,y) in enumerate(zip(left, right)) if x >= y]
        maximum = max(bad)
        print(i, "last nonstrict through", limit, ":", maximum,
              "counts", (left[maximum],right[maximum]), "next", (left[maximum+1],right[maximum+1]))
    strict = [n for n in range(50) if all(a[n] < b[n] for a, b in pairwise(table))]
    assert strict == list(range(18, 50, 2))
