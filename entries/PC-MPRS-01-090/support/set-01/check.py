"""Compare the classification with the defining product in A070251."""
from math import gcd, prod


def main():
    for n in range(1, 2001):
        terms = [j for j in range(1, n) if gcd(j, n) > 1 and n % j]
        value = prod(terms)
        prime = n > 1 and all(n % j for j in range(2, n))
        if n in (1, 4) or prime:
            ok = value == 1
        elif n in (8, 9):
            ok = value == 6
        else:
            ok = value % 4 == 0
        if not ok:
            raise ArithmeticError(n)
    print("A070251 checked by direct multiplication for 1 through 2000.")


if __name__ == "__main__":
    main()
