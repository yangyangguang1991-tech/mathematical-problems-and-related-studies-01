"""Reproduce the exact finite certificate for the preperiod at powers of 43."""
import json

P = 43
MODULUS = P ** 2
LAST_TERM = 1808  # r=1809 needs E_(r-1).


def entringer(modulus, last):
    row = [1]
    result = [1]
    for n in range(1, last + 1):
        next_row = [0] * (n + 1)
        for j in range(1, n + 1):
            next_row[j] = (next_row[j - 1] + row[n - j]) % modulus
        row = next_row
        result.append(row[n])
    return result


def gaussian_frequency(modulus, last):
    """Real parts of the finite Gaussian expansion for E_n, n >= 1."""
    assert modulus % 2 == 1
    # q=1 mod4 gives 2/(1-i^q)=1+i; q=3 mod4 gives 1-i.
    signs = (1, -1, -1, 1) if modulus % 4 == 1 else (1, 1, -1, -1)
    result = [1] + [0] * last
    for j in range(1, modulus):
        power = 1
        for n in range(1, last + 1):
            power = power * j % modulus
            if not power:
                break
            result[n] += signs[(modulus - 1 - j + n) % 4] * power
    return [v % modulus for v in result]


def main():
    values = entringer(MODULUS, LAST_TERM)
    assert values == gaussian_frequency(MODULUS, LAST_TERM)
    one = [r % 42 for r in range(2, 44) if values[r-1] % P == 0]
    two = [r for r in range(4, 1810)
           if values[r-1] % P == 0 and values[r-2] == 0]
    seed = values[977:980]
    assert one == [13, 14, 28] and two == [980]
    assert seed == [1345, 0, 1505] and seed[0] % P == 12
    print(json.dumps({"modulus": MODULUS, "terms_independently_compared": len(values),
                      "drop_at_least_one_mod_42": one, "drop_at_least_two_mod_1806": two,
                      "E977_E978_E979_mod_1849": seed, "E977_mod_43": seed[0] % P},
                     indent=2))


if __name__ == "__main__":
    main()
