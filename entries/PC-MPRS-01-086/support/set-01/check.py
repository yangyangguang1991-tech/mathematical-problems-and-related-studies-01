"""Compare the statement of A265310 with a direct divisibility test."""
from math import prod


def prime(k):
    return k >= 2 and all(k % a for a in range(2, k))


def main():
    smaller = 1
    for n in range(1, 3001):
        d = prod(a for a in range(1, n + 1) if n % a == 0)
        current = smaller * n
        actual = n == 1 or smaller % d != 0
        prediction = (n in (1, 8, 9) or prime(n)
                      or (n % 2 == 0 and prime(n // 2)))
        if current % d or actual != prediction:
            raise ArithmeticError(n)
        smaller = current
    print("A265310 fixed points checked for 1 through 3000.")


if __name__ == "__main__":
    main()
