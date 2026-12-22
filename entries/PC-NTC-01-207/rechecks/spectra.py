"""Independent Sturm check using exact block division by Euler's product."""

from argparse import ArgumentParser
from hashlib import sha256
from math import isqrt
from pathlib import Path
from csv import DictWriter, DictReader


PAIRS = (
    (11, 5), (13, 6), (17, 8), (19, 9), (23, 11), (31, 3), (37, 6),
    (41, 8), (43, 9), (47, 11), (59, 6), (61, 6), (67, 10), (71, 13),
    (79, 3), (83, 5), (89, 9), (103, 3), (107, 6), (109, 6), (113, 9),
)
MAX_INDEX = 1163263
BLOCK = 2048
WORD_MASK = 65535
COEFFICIENT_HASH = "67dc0daef5b6593fc64faeb7f06fd170edd74a5ef7ded92155c669c832a30c50"
EARLIER_HASH = "f329f255c5d1047fdb7bb53e0ba138e01b9c9170dce7653217f4347046b01eee"


def euler_terms(bound):
    terms = []
    for j in range(1, isqrt(bound) + 2):
        first = j*(3*j - 1)//2
        if first > bound:
            break
        sign = -1 if j % 2 else 1
        for degree in (first, first + j):
            if degree <= bound:
                terms.append((degree, sign))
    return terms


def quotient(bound):
    terms = euler_terms(bound)
    numerator = bytearray(8*(bound + 1))
    numerator[0] = 1
    for degree, sign in terms:
        if 2*degree <= bound:
            pos = 16*degree
            numerator[pos:pos + 2] = (sign & WORD_MASK).to_bytes(2, "little")
    inverse = [1]
    for n in range(1, BLOCK):
        value = 0
        for degree, sign in terms:
            if degree > n:
                break
            value -= sign*inverse[n - degree]
        inverse.append(value & WORD_MASK)
    inverse_packed = int.from_bytes(b"".join(v.to_bytes(8, "little") for v in inverse), "little")
    raw = bytearray(8*(bound + 1))
    known = memoryview(raw)
    target = memoryview(numerator)
    for start in range(0, bound + 1, BLOCK):
        end = min(bound + 1, start + BLOCK)
        size = end - start
        ones = ((1 << (64*size)) - 1)//((1 << 64) - 1)
        mask = WORD_MASK*ones
        # This bias keeps all signed sums positive in their own lanes.
        bias = (len(terms) + 2) << 16
        rhs = bias*ones + int.from_bytes(target[8*start:8*end], "little")
        for degree, sign in terms:
            if degree >= end:
                break
            lo = max(0, degree - start)
            hi = min(size, degree)
            if lo >= hi:
                continue
            piece = known[8*(start + lo - degree):8*(start + hi - degree)]
            contribution = int.from_bytes(piece, "little") << (64*lo)
            rhs += contribution if sign < 0 else -contribution
        # Each convolution coefficient is at most BLOCK*(2^16-1)^2 < 2^64.
        result = ((rhs & mask)*inverse_packed) & mask
        known[8*start:8*end] = result.to_bytes(8*size, "little")
    low_bytes = bytearray(2*(bound + 1))
    low_bytes[0::2] = raw[0::8]
    low_bytes[1::2] = raw[1::8]
    return low_bytes


def coefficient(data, n):
    assert 0 <= 2*n < len(data)
    return int.from_bytes(data[2*n:2*n + 2], "little")


def verify():
    data = quotient(MAX_INDEX)
    digest = sha256(data).hexdigest()
    assert digest == COEFFICIENT_HASH
    assert coefficient(data, MAX_INDEX) == 2624
    # Independent verification against all 209,327 staircase coefficients.
    lower = data[:2*209327]
    three_bytes = bytearray(3*209327)
    three_bytes[0::3] = lower[0::2]
    three_bytes[1::3] = lower[1::2]
    assert sha256(three_bytes).hexdigest() == EARLIER_HASH

    rows = []
    for p, k in PAIRS:
        assert p*p % 24 == 1 and all(p % d for d in range(2, isqrt(p) + 1))
        weight = 1 << (k - 2)
        bound = 192*weight
        character = 1 if p % 8 in (1, 7) else -1
        multiplier = character*pow(p, weight - 1, 65536)
        assert (multiplier - character*pow(p, -1, 1 << k)) % (1 << k) == 0
        hecke_bytes = bytearray()
        divisible_by_p = 0
        for m in range(p % 24, bound + 1, 24):
            index = (p*m - 1)//24
            value = coefficient(data, index)
            if m % p == 0:
                divisible_by_p += 1
                value += multiplier*coefficient(data, (m//p - 1)//24)
            assert value % (1 << k) == 0, (p, k, m, value)
            hecke_bytes.extend((value & WORD_MASK).to_bytes(2, "little"))
        rows.append(dict(p=p, k=k, weight=weight, sturm_bound=bound,
                         tested=len(hecke_bytes)//2, multiples_of_p=divisible_by_p,
                         largest_Q_index=index, hecke_mod_65536_sha256=sha256(hecke_bytes).hexdigest()))
    assert max(row["largest_Q_index"] for row in rows) == 1163261
    assert sum(r['tested'] for r in rows)==32688
    return data, dict(modulus=65536, maximum_index=MAX_INDEX, coefficient_sha256=digest,
                last_Q_mod_65536=2624, level=1152, gamma0_index=2304, rows=rows,
                total_checked=sum(row["tested"] for row in rows))


BOUND = 209326
FIELDS = (
    "p", "k", "r", "positive_n", "positive_N", "positive_Q_mod_65536",
    "nonnegative_index_n", "nonnegative_index_N", "nonnegative_index_Q_mod_65536",
)
TABLE_HASH = "f329f255c5d1047fdb7bb53e0ba138e01b9c9170dce7653217f4347046b01eee"


def coefficients(bound):
    """Q(i) mod 65536, three little-endian bytes per i."""
    slots = bound + 1
    full_mask = int.from_bytes(b"\xff\xff\x00" * slots, "little")
    restricted = 1
    total = 1
    for d in range(1, (isqrt(8*bound + 1) - 1)//2 + 1):
        triangle = d*(d + 1)//2
        needed = slots - triangle
        mask = full_mask & ((1 << (24*needed)) - 1)
        restricted &= mask
        step = d
        # 1/(1-q^d) = product_j (1+q^(d*2^j)) as a formal power series.
        while step < needed:
            restricted = (restricted + (restricted << (24*step))) & mask
            step *= 2
        total = (total + (restricted << (24*triangle))) & full_mask
    return total.to_bytes(3*slots, "little")


def value_at(data, index):
    offset = 3*index
    return int.from_bytes(data[offset:offset + 3], "little")


def first(data, p, k, n):
    c = (p*p - 1)//24
    low_mask = 2**k - 1
    while 3*(p*n + c + 1) <= len(data):
        index = p*n + c
        assert index >= 0
        value = value_at(data, index)
        assert value & low_mask == 0
        if value & (1 << k):
            return n, index, value
        n += p
    raise AssertionError(("unresolved class", p, n % p))


def rows(data):
    for p, k in PAIRS:
        c = (p*p - 1)//24
        for r in range(1, p):
            first_positive = first(data, p, k, r)
            candidate = r - p*((p*r + c)//(p*p))
            assert p*candidate + c >= 0 > p*(candidate - p) + c
            first_nonnegative = first(data, p, k, candidate)
            yield dict(zip(FIELDS, (p, k, r, *first_positive, *first_nonnegative)))


def direct_oracle(data):
    bound = 500
    counts = [1] + [0]*bound
    for part in range(1, bound + 1):
        for n in range(bound, part - 1, -1):
            counts[n] += counts[n - part]
    assert all(value_at(data, i) == count % 65536 for i, count in enumerate(counts))



def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="export a new CSV file")
    args = parser.parse_args()
    data, record = verify()
    print("Sturm tests for the 21 rows", record["total_checked"])
    print("Coefficient digest through", MAX_INDEX, record["coefficient_sha256"])
    tab = dict(PAIRS)
    tab.update({5:2, 7:3, 29:2, 53:2, 73:1, 97:1, 101:2, 127:3, 131:7})
    ps = [p for p in range(5,132) if all(p%d for d in range(2,isqrt(p)+1))]
    assert sorted(tab) == ps
    for p in ps:
        k = tab[p]
        # Verify every lower bound in the extended table as well.
        w = 1 << (max(k,3)-2)
        a = (1 if p%8 in (1,7) else -1)*pow(p,w-1,65536)
        for m in range(p%24,192*w+1,24):
            r = coefficient(data,(p*m-1)//24)
            if m%p == 0:
                r += a*coefficient(data,(m//p-1)//24)
            assert r%(1<<k) == 0
        seed = {7:127,11:227,13:157,17:137,19:163,23:167}
        t = seed[p%24] if p in dict(PAIRS) else next(
            t for t in range(p+24,100000,24) if t%p and
            coefficient(data,(t*p-1)//24)%(2<<k)==(1<<k))
        assert t>p and t%p and (t-p)%24==0
        n = (t-p)//24
        N = p*n+(p*p-1)//24
        val = coefficient(data,N)
        assert val%(2<<k) == (1<<k)
        print("p k u n N residue",p,k,t,n,N,val)
    second = coefficients(BOUND)
    direct_oracle(second)
    assert sha256(second).hexdigest() == EARLIER_HASH
    assert all(value_at(second,i)==coefficient(data,i) for i in range(BOUND+1))
    table = list(rows(second))
    assert len(table)==1202
    assert sum(z['positive_n']!=z['nonnegative_index_n'] for z in table)==32
    last = max(table,key=lambda z:z["positive_N"])
    assert tuple(last[f] for f in FIELDS[:6])==(103,3,71,2028,209326,60424)
    if args.write:
        with args.write.open("x",encoding="utf8",newline="") as f:
            writer=DictWriter(f,fieldnames=FIELDS,lineterminator="\n")
            writer.writeheader()
            writer.writerows(table)
    else:
        with Path(__file__).with_name("minima.csv").open(encoding="utf8",newline="") as f:
            assert table==[{k:int(v) for k,v in row.items()} for row in DictReader(f)]
    print("Classes",len(table),"different first witnesses",32)
    print("Largest first positive index",last["positive_N"])

if __name__ == "__main__":
    main()
