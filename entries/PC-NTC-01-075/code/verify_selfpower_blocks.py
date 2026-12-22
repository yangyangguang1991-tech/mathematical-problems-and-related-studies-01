"""Independent exact arithmetic checks for trimmed blocks of self-powers."""
from collections import Counter
import json


def direct(n, base, length):
    value = n**n
    while value % base == 0:
        value //= base
    return value % (base**length)


def dyadic(n, exponent, length):
    valuation = (n & -n).bit_length() - 1
    odd_part = n >> valuation
    remainder = valuation * n % exponent
    modulus = 1 << (length * exponent)
    return (pow(odd_part, n, modulus) << remainder) % modulus


def least_period(word):
    # Failure function of a single complete period.
    border = [0] * len(word)
    for i in range(1, len(word)):
        j = border[i - 1]
        while j and word[i] != word[j]:
            j = border[j - 1]
        if word[i] == word[j]:
            j += 1
        border[i] = j
    candidate = len(word) - border[-1]
    return candidate if len(word) % candidate == 0 else len(word)


def verify():
    counts = Counter()
    full_words = []
    for a in (1, 2, 4, 8, 16):
        for k in range(1, 9):
            modulus = 1 << (a * k)
            for n in range(1, 151):
                assert direct(n, 2**a, k) == dyadic(n, a, k)
                counts["direct_exact_integers"] += 1
            for n in [*range(1, 151), modulus - 1, modulus, 2 * modulus, 3 * modulus]:
                assert dyadic(n, a, k) == dyadic(n + modulus, a, k)
                counts["period_translations"] += 1
            if modulus <= 65536:
                word = [dyadic(n, a, k) for n in range(1, modulus + 1)]
                answer = least_period(word)
                assert answer == (1 if modulus == 2 else modulus)
                full_words.append({"base": 2**a, "length": k, "least_period": answer})
            if modulus >= 4:
                h = modulus // 2
                assert (dyadic(1, a, k), dyadic(1 + h, a, k)) == (1, 1 + h)
                counts["half_period_witnesses"] += 1
    for b in range(2, 41):
        for k in (2, 3, 4):
            for n in range(1, 61):
                assert direct(n, b, k) % b == direct(n, b, 1)
                counts["projection_comparisons"] += 1
    return {"counts": dict(counts), "complete_period_words": full_words}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
